"""Offline successor-chain check. Inspect account membership and code hashes only."""
import csv, io, json, sys
from pathlib import Path
from functools import lru_cache
M = (1 << 64) - 1
ROT = (0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14)
RC = [int(n, 16) for n in '1 8082 800000000000808a 8000000080008000 808b 80000001 8000000080008081\n8000000000008009 8a 88 80008009 8000000a 8000808b 800000000000008b 8000000000008089\n8000000000008003 8000000000008002 8000000000000080 800a 800000008000000a 8000000080008081\n8000000000008080 80000001 8000000080008008'.split()]

def require(b, msg='invalid input'):
    if not b:
        raise ValueError(msg)

def rot(x, n):
    return (x << n | x >> 64 - n) & M

@lru_cache(3500)
def keccak(x):
    raw = bytearray(x) + b'\x01'
    raw += bytes(-len(raw) % 136)
    raw[-1] |= 128
    a = [0] * 25
    for p in range(0, len(raw), 136):
        for i in range(17):
            a[i] ^= int.from_bytes(raw[p + 8 * i:p + 8 * i + 8], 'little')
        for rc in RC:
            c = [a[i] ^ a[i + 5] ^ a[i + 10] ^ a[i + 15] ^ a[i + 20] for i in range(5)]
            d = [c[i - 1] ^ rot(c[(i + 1) % 5], 1) for i in range(5)]
            b = [0] * 25
            for i, r in enumerate(ROT):
                x, y = (i % 5, i // 5)
                b[y + 5 * ((2 * x + 3 * y) % 5)] = rot(a[i] ^ d[x], r)
            for j in range(0, 25, 5):
                for i in range(5):
                    a[j + i] = b[j + i] ^ ~b[j + (i + 1) % 5] & b[j + (i + 2) % 5]
            a[0] ^= rc
    return b''.join((v.to_bytes(8, 'little') for v in a[:4]))

def integer(n):
    return n.to_bytes((n.bit_length() + 7) // 8, 'big')

def hx(x):
    return bytes.fromhex(x.removeprefix('0x'))

def enc(val):
    if isinstance(val, list):
        data = b''.join(map(enc, val))
        pref = 192
    else:
        if len(val) == 1 and val[0] < 128:
            return val
        data, pref = (val, 128)
    n = len(data)
    if n <= 55:
        return bytes([pref + n]) + data
    nn = integer(n)
    return bytes([pref + 55 + len(nn)]) + nn + data

def unpack(data, p):
    h = data[p]
    p += 1
    if h < 128:
        return (bytes([h]), p)
    n = h - (192 if h >= 192 else 128)
    if n > 55:
        end = p + n - 55
        n = int.from_bytes(data[p:end], 'big')
        p = end
    end = p + n
    require(end <= len(data), 'short RLP')
    if h < 192:
        return (data[p:end], end)
    out = []
    while p < end:
        item, p = unpack(data, p)
        out.append(item)
    require(p == end)
    return (out, end)

def dec(data):
    val, n = unpack(data, 0)
    require(n == len(data) and enc(val) == data, 'RLP mismatch')
    return val

def header(h):
    names = 'parentHash sha3Uncles miner stateRoot transactionsRoot receiptsRoot logsBloom difficulty number gasLimit gasUsed timestamp extraData mixHash nonce baseFeePerGas withdrawalsRoot'.split()
    quantities = 'difficulty number gasLimit gasUsed timestamp baseFeePerGas'.split()
    return '0x' + keccak(enc([integer(int(h[k], 16)) if k in quantities else hx(h[k]) for k in names])).hex()

def lookup(root, key, nodes):
    require(len(key) == 64 and bytes.fromhex(key).hex() == key, 'trie path')
    hashed = {keccak(hx(x)): hx(x) for x in nodes}
    ptr = hx(root)
    for _ in range(66):
        if not ptr:
            return None
        if isinstance(ptr, list):
            node = ptr
        else:
            require(len(ptr) == 32 and ptr in hashed, 'unproven link')
            node = dec(hashed[ptr])
        if len(node) == 17:
            if not key:
                return node[16] or None
            ptr, key = (node[int(key[0], 16)], key[1:])
        else:
            require(len(node) == 2)
            path = node[0].hex()
            flag = int(path[0], 16)
            require(flag < 4 and (flag & 1 or path[1] == '0'), 'compact path')
            path = path[1 if flag & 1 else 2:]
            if not key.startswith(path):
                return None
            key = key[len(path):]
            if flag >= 2:
                return node[1] if not key else None
            require(len(path) > 0)
            ptr = node[1]
    raise ValueError('path overflow')


DATA = Path(__file__).resolve().parents[1] / 'data'
ANCHORS = [
    '0xac64a02522c4da1c7641bce90ecd6af7ddf97445367d345ff0988764f288e442',
    '0xe55d0e6c6d05aac815f51f6a44e5ac8f5b200c2dcf4ff3e35df017f902e72a11',
    '0x5bea17c5226f2794d8c4aee8754e852060e4ff683aa949d55a8fa8a17b6f2077'
]


def verify(obj=None):
    from decimal import Decimal
    require(keccak(b'').hex() == 'c5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470', 'Keccak')
    if obj is None:
        obj = json.loads((DATA / 'opening-proofs.json').read_text())
    headers = obj['headers']
    cross = json.loads((DATA / 'block-crosscheck.json').read_text())['blocks']
    require(len(headers) == len(cross) == 3 and obj['chain_id'] == 1490)
    require(headers[1]['parentHash'] == ANCHORS[0], 'parent')
    require(headers[1]['stateRoot'] == headers[0]['stateRoot'], 'opening state change')
    require(len(obj['sample']) == 44)
    accounts, totals = io.StringIO(), io.StringIO()
    aw, tw = [csv.writer(f, lineterminator='\n') for f in (accounts, totals)]
    aw.writerow(['block', 'registry_label', 'address', 'account', 'code_hash', 'storage_root'])
    tw.writerow(['block', 'sample', 'present', 'absent', 'with_code', 'registry_size', 'registry_with_code'])
    seen, amounts = {}, {}
    for pos, n in enumerate([0, 1, 5209284]):
        h, live = headers[pos], cross[pos]
        require(header(h) == h['hash'] == ANCHORS[pos] == live['hash'], 'header')
        require(int(h['number'], 16) == n == int(live['number']), 'height')
        require(int(h['timestamp'], 16) == int(live['timestamp']), 'time')
        require(h['stateRoot'] == live['stateRoot'], 'state root')
        counts = entries = contracts = named = 0
        absent = set()
        for path, rec in sorted(obj['sample'].items(), key=lambda pair: pair[1].get('label', '')):
            label, address = rec.get('label'), rec.get('address')
            if label:
                require(len(hx(address)) == 20 and keccak(hx(address)).hex() == path, 'registry path')
                seen[label] = address
                named += 1
            nodes = [obj['nodes'][i] for i in rec['proofs'][str(n)]]
            val = lookup(h['stateRoot'], path, nodes)
            if val is None:
                if label:
                    absent.add(label)
                    aw.writerow([n, label, address, 'absent', '', ''])
                continue
            fields = dec(val)
            require(len(fields) == 4 and len(fields[2]) == len(fields[3]) == 32, 'account fields')
            code = fields[3] != keccak(b'')
            counts += int(code)
            entries += 1
            if label:
                contracts += int(code)
                amounts[n, label] = int.from_bytes(fields[1], 'big')
                aw.writerow([n, label, address, 'code' if code else 'empty code',
                             '0x' + fields[3].hex(), '0x' + fields[2].hex()])
        tw.writerow([n, 44, entries, 44-entries, counts, named, contracts])
        require(named == len(seen) == 16)
        if n in [0, 1]:
            require((entries, counts, contracts) == (27, 15, 14), 'opening totals')
            require(absent == {'ContractRegistry', 'RebaseInfo'}, 'opening absences')
        else:
            require((entries, counts) == (29, 16), 'comparison totals')
    events = list(csv.DictReader((DATA / 'event-signatures.csv').read_text().splitlines()))
    require(len(events) == 64)
    for event in events:
        require('0x' + keccak(event['event_signature'].encode()).hex() == event['topic0'], 'event topic')
        require(seen.get(event['label'], '') == event['registry_address'], 'event address')
    reads = list(csv.DictReader((DATA / 'supply-reads.csv').read_text().splitlines()))
    require(len(reads) == 10)
    for row in reads:
        raw = int(row['raw_hex'], 16)
        require(seen[row['registry_label']] == row['address'])
        require(Decimal(raw).scaleb(-18) == Decimal(row['units_if_18_decimals']), 'scaling')
        if row['call'] == 'nativeBalance':
            require(raw == amounts[int(row['block']), row['registry_label']], 'proved balance')
    return {'opening-accounts.csv': accounts.getvalue(), 'proof-totals.csv': totals.getvalue()}


if __name__ == '__main__':
    tables = verify()
    if len(sys.argv) == 2 and sys.argv[1] in tables:
        sys.stdout.write(tables[sys.argv[1]])
    else:
        for name, text in tables.items():
            require(text == (DATA / name).read_text(), 'table mismatch ' + name)
        print('Three headers, 132 account proofs, 64 event topics and two result tables checked.')
