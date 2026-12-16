# V1 monetary rules and the chain boundary

[Overview](../README.md) · [Replay the checks](../checks/README.md) · [Source register](../SOURCES.md)

**The strongest reproducible result concerns the successor opening.** It fixes the state against which a future V1 closing ledger can be compared. The old genesis, accepted V1 close and transformation rules remain open.

## Historical releases and the rebase

The [release records](../data/legacy-releases.csv) include a September 2023 testnet release, RC2 in January 2024 and three RC3 tags in April. The tag commits identify source references. Pin the binary build, genesis and fork settings actually run by independent validators before assigning code to a block interval. The [related protocol review](../SOURCES.md#t7) documents an access limitation affecting historical source. The [rebase source fingerprint](../SOURCES.md#archived-source-fingerprints) lets anyone compare a recovered copy.

The [September 2023 announcement](../SOURCES.md#r1) advertised a transaction-dependent 32% APR. In the archived [ProcessRebase logic](../SOURCES.md#t1), a candidate boundary occurs every 17,280 blocks. The rule compares the indexed 60 million reference amount to 250 million **before** the update. Neither constant supplies the number of units circulating at the close.

For a valid starting index, let `I` be the integer rebase index, `N` the number of successful prior rebases and `C` the prior epoch transaction count. The model uses integer division.

```text
target = 10,000 + 100 × N
weight = minimum(125, floor(100 × C / target))
if weight >= 75 and 60,000,000 × I < 250,000,000 × 100,000,000
    increment = floor(87,671 × weight / 100)
    I_next = floor(I × (100,000,000 + increment) / 100,000,000)
    N_next = N + 1
otherwise the index and success count stay unchanged
```

| First period transactions | Weight applied | First change | Change over 365 modeled periods |
|---:|---:|---:|---:|
| 7,499 | Skipped | 0% | 0% |
| 7,500 | 75% | 0.065753% | 27.114479% |
| 10,000 | 100% | 0.087671% | 37.693135% |
| 12,500 | 125% | 0.109588% | 49.149006% |

The [illustrative model](../data/rebase-model.csv) adjusts later counts to keep the same fraction of the changing target. At target, multiplying the first percentage by 365 gives **31.999915%** simple. Reapplying the integer rule turns 1,000 model units into **1,376.93135** over 365 qualifying periods. The actual timeline requires block cadence, prior index, transaction counts, transaction eligibility, skipped periods and active code versions. The archived function starts the next counter with the boundary block’s current transactions. A replay should check exactly where those transactions landed.

## Three public header checks

The sample was collected on chain ID 1490 on October 30, 2026 UTC. [Separate reads on December 16](../data/block-crosscheck.json) matched each block hash and state root. The network number alone cannot distinguish ledger histories. The three headers do not prove every intervening link.

| Successor height | UTC from header | Block hash |
|---:|---|---|
| 0 | Timestamp zero | `0xac64a02522c4da1c7641bce90ecd6af7ddf97445367d345ff0988764f288e442` |
| 1 | 2026-01-01 10:58:50 | `0xe55d0e6c6d05aac815f51f6a44e5ac8f5b200c2dcf4ff3e35df017f902e72a11` |
| 5,209,284 | 2026-10-30 03:11:24 | `0x5bea17c5226f2794d8c4aee8754e852060e4ff683aa949d55a8fa8a17b6f2077` |

Block 1 names block 0 as its parent. Both have state root `0x80123df67c2ebb103dbd10bff86c0e118a5949b7a516751d6b026de23d798ec2`. The zero timestamp cannot date the migration. Block 1 supplies a dated reference only.

## What the account proofs establish

| Block | Selected paths | Present | Absent | With code | With code among 16 named entries |
|---:|---:|---:|---:|---:|---:|
| 0 | 44 | 27 | 17 | 15 | 14 |
| 1 | 44 | 27 | 17 | 15 | 14 |
| 5,209,284 | 44 | 29 | 15 | 16 | 14 |

[Proof inputs](../data/opening-proofs.json) · [Recomputed totals](../data/proof-totals.csv) · [Named accounts, code hashes and storage roots](../data/opening-accounts.csv)

The 132 checks are 44 paths at three heights. Two heights share a root. The 16 populated mainnet registry addresses include Vortex, Boosters, VIBE, CoreStake and ValidatorRegistry. At opening the ContractRegistry and RebaseInfo addresses were absent. The native VTRUBridged field was blank and excluded. Absence at one path does not establish the loss of a function or a user balance. A proxy can retain the same code hash while its implementation changes.

The [deployment coverage table](../data/deployment-coverage.csv) records code returned for all 18 listed proxies and 80 of 189 distinct implementation addresses. The remaining 109 were outside the implementation sample. Ten proxy deployment transaction lookups returned null. The table summarizes historic queries. It provides no proof that missing transactions were deleted, that every implementation was active or that the balances were preserved.

## Opening supply reads

The [archived calls](../data/supply-reads.csv) returned the following at blocks 0 and 1, assuming 18 decimals. Native account values can be verified from the included proofs. Contract call results are archived observations. Reproducing those results independently requires historical state and the applicable implementation.

| Query | Scaled units | What can be concluded |
|---|---:|---|
| VTRU contract `totalSupply()` | 60,000,000 | Value returned by that method |
| VTRU contract `tokenSupply()` | 1,423,940.3 | Separate method for the locked supply field in the recovered code |
| VTRU contract native balance | 1,533,931.831041087224963725 | Native amount held at the contract address |
| wVTRU contract `totalSupply()` | 1,053,514.975449951252460957 | Reported wrapper units |
| wVTRU contract native balance | 1,060,480.351974520387827991 | Native amount held by the wrapper address |

In the [recovered VTRU code](../SOURCES.md#g12), the two methods return separate fields, `nativeSupply` and `lockedSupply`, respectively. Verify the active proxy implementation before applying that interpretation to these calls. The [wrapper code](../SOURCES.md#g17) has separate mint and burn accounting. The proof authenticates the native balances only. Subtracting wrapper supply from native units at that address gives **6,965.376524569135367034** under a one-to-one comparison. Possible accounting categories include pending redemption, fees or unrelated deposits. Their role is unverified. Adding the native and wrapped figures risks double counting. None of these calls establishes the closing V1 supply.

## Evidence needed to finish the transition

1. Identify the V1 genesis, terminal block number, block hash, parent, UTC timestamp, state and receipts roots. Confirm the accepted cutoff separately from the last block any node produced.
2. Recover the allocation file, executable conversion logic, version, parameters, exclusions, invalid records, approvals and a hash of each input and output.
3. Map each old position to a successor entry or an explicit exception. Resolve chain, contract, implementation, decimals, ID, claim state and event ordering. Separate treasury holdings, backing, vesting, pooled principal and earned but unpaid amounts.
4. Test withdrawals and distributions after the snapshot separately from the opening credit. Preserve payments, denials, disputes and replacement elections. State which discrepancies remain unresolved.

[Review VaWa’s dates](SNAPSHOTS.md) · [Request list](OUTSTANDING_QUESTIONS.md#closing-records-and-continuity)
