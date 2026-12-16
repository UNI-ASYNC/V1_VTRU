# Reproduce the evidence checks

[Overview](../README.md) · [Chain findings](../research/CHAIN_EVIDENCE.md) · [Source search](../research/SABONG_SOURCE.md) · [Source files and Git blob IDs](../data/source-pins.csv)

## Offline verification

Use an unmodified checkout and Python 3.10 or newer. The checks use the standard library. Run from the root with no wallet, keys or network connections.

```sh
python -B checks/verify.py
```

The expected result is **12 passing tests**. A successful run verifies consistency with this evidence set. It cannot prove a sale, a complete chain history, an unobserved migration, or the historical completeness of a public web page.

| Check | Scope |
|---|---|
| 1–3 | Encode and hash three headers, verify the opening parent link and shared root, traverse 132 account paths, check 64 event topics and reject two deliberately altered inputs |
| 4–5 | Check rebase thresholds, the changing target and upper weight, then regenerate all five scenarios |
| 6–8 | Check PinkSale display arithmetic, advertised terms and the opening wrapper comparison |
| 9–11 | Check date mappings, source references, question counts, repository history and deployment coverage |
| 12 | Verify each listed public file by byte count and SHA-256 against the release inventory |

To inspect the generated tables without changing evidence, use these commands. The last command writes a separate example CSV in the working directory.

```sh
python -B checks/opening.py
python -B checks/opening.py proof-totals.csv
python -B checks/opening.py opening-accounts.csv
python -B checks/model_rebase.py rebase-example.csv
```

### How the proof data works

[opening-proofs.json](../data/opening-proofs.json) contains the consensus header fields used here, 44 account trie paths, and a shared list of encoded proof nodes. Each path has node indices for heights 0, 1 and 5,209,284. For the 16 mainnet registry addresses we recompute the path using Keccak-256 of the 20 address bytes. Other sample paths are identified only by their 32-byte trie keys. These public proof nodes can encode balances and a known address can be tested against a path. No holder attribution accompanies the sample.

The verifier uses Ethereum Keccak and recursive length prefix encoding. It recomputes the header hashes and compares them to the [later block reads](../data/block-crosscheck.json). It follows each proof from its state root to a matching account or a demonstrated exclusion. A missing referenced node fails the test. An account with an empty code hash differs from an absent account. The script checks native balances for the two supply addresses. It does not authenticate individual storage slots, execute bytecode or validate consensus from genesis.

An independent archive reader can query `eth_chainId`, `eth_getBlockByNumber` and `eth_getProof` at those heights and compare the returned state roots and code hashes. Use an empty storage-key list for the account-only proof. For the historic calls, use `eth_call` against each named address at the exact block. Record failures as unavailable. Confirm the implementation and decimals before interpreting the results. Recheck the V1 side on an independently identified V1 ledger.

## Public source checks

The optional commands below make read-only requests to public GitHub endpoints. They do not execute downloaded files. No credentials are needed. Missing files, rate limits or a network failure may prevent a fresh check.

```sh
python -B checks/source_pins.py --online
python -B checks/sabong_paths.py
```

The first compares 14 public files with Git blob identifiers and selected SHA-256 digests. The second retrieves two pinned file-name inventories for a later Unity project. For this release we checked the downloaded GitHub objects with the same comparison functions and checked both complete path lists through the GitHub connection. We did not test direct network access from every environment.

To test a separately recovered original token source file, substitute the path to that file. The command only reads and hashes it.

```sh
python -B checks/source_pins.py --sevox /path/to/SEVOX.sol
```

The expected digest comes from the [Cyberscope review](../SOURCES.md#g7). An exact-byte match is a source identification step. A mismatch may reflect line endings, a flattened file or another revision. This check says nothing about the completeness of the original application.

## Review limitations

The [inventory](../PUBLICATION_INVENTORY.md) distinguishes raw proof inputs, tabular observations, links and analysis. The inventory itself is versioned by Git. If you change a file intentionally, the byte check will report that difference. Use the repository commit ID to identify the edition under review.
