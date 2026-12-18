# Vitruveo — Conception through V1

Independent public research on Vitruveo from conception through V1. Covers token supply, validators, NFT sales, Vortex and AI Wars, Sabong Evolution, EARN and the evidence for the V1 cutoff.

**UNI-ASYNC Research · 18 December 2026 · Public historical review, open investigation**

The public record connects Vortex to the AIWARS dashboard and identifies V1 code that tracked a Sabong marketing balance. We can also verify the successor’s opening state for a selected set of accounts. **The accepted V1 closing block, complete asset ledger and holder-by-holder settlement remain unresolved.** Successor evidence is used only to test continuity.

## Read the investigation

| Report | What it covers |
|---|---|
| [1. From Vulcan to Vitruveo V1](research/V1_REVIEW.md) | Origins, rebase promises, Boosters, creator revenue, Points, staking, validators, VIBE and treasury records |
| [2. VLOX, Vortex, VERSE and AI Wars](research/FILM_AND_NFTS.md) | Pricing and mint routes, the 2025 dashboard change, film funding and delivery evidence |
| [3. Sabong Evolution and Sabong Studios](research/SABONG.md) | Burn-Proof Wallet, Cockpit, BTC multiplier, SEVO-X, EARN versions, EFT, S3U, Partner NFTs, Eggs, Hatchlings and Permits |
| [4. Search for the original Sabong code](research/SABONG_SOURCE.md) | V1 commits, historical GitHub copies, the audited SEVO-X file fingerprint and unresolved source ownership |
| [5. VaWa’s snapshot dates](research/SNAPSHOTS.md) | Six windows from December 30, 2025 to January 15, 2026, frozen and live balances, and missing block references |
| [6. V1 monetary rules and the chain boundary](research/CHAIN_EVIDENCE.md) | Rebase model, supply calls, three block headers, 132 account proofs and limits of the opening sample |
| [7. Outstanding questions](research/OUTSTANDING_QUESTIONS.md) | 73 questions with the evidence needed for each, including 29 core Sabong questions and six for VaWa |
| [8. Legacy: Vulcan governance and treasury custody](research/LEGACY_CUSTODY_2023.md) | December 2022–July 2023 development and restructuring statements, public Safe reference and open custody questions |

## Findings at a glance

- **Legacy custody.** The [July 2023 public announcement](research/LEGACY_CUSTODY_2023.md) reported a change in treasury control, development and operating expenses of $6.2–6.5 million, and a pending bridge transfer. These are issuer representations; the expense and treasury ledgers need verification.
- **NFT sales.** Vitruveo [reported more than $1 million](SOURCES.md#p8) in combined Booster and Super Booster sales. The release does not state a film budget. The [Vortex-to-AIWARS change](SOURCES.md#g5) establishes a dashboard connection, leaving any production agreement and use of funds open.
- **Sabong.** [January 2025 source changes](research/SABONG_SOURCE.md) show the addition, correction and removal of a marketing balance entry in Scope. We have not identified the original complete Sabong platform repository. The [SEVO-X listing](SOURCES.md#s1) shows a canceled pool and a displayed contribution figure. Refunds and net receipts require transaction records.
- **Claims.** The [EARN descriptions](research/SABONG.md) differ on payout denomination. The staking update distinguishes APR from net BTC multiplier gains. The daily factors, order-level rules and settled payments are necessary to calculate a holder’s balance.
- **Snapshot limits.** VaWa lists different dates for claims, token balances and stakes. The [coverage table](data/tracker-coverage.csv) maps all 84 entries in its public supported-assets list, including external networks. The number of V1 coins and the final ledger remain open.
- **Opening proof.** Of 16 populated registry addresses examined at successor genesis, [14 had code](data/opening-accounts.csv). Two were absent at their listed addresses. A contract’s presence alone cannot establish that a holder’s rights or balances carried over.

## Research materials

[Original sources and attribution](SOURCES.md) · [Evidence and verification guide](checks/README.md) · [Publication inventory](PUBLICATION_INVENTORY.md) · [File hashes](PUBLICATION_INVENTORY.csv)

| Data | Direct links |
|---|---|
| Products and outstanding records | [Asset register](data/asset-register.csv) · [Question register](data/questions.csv) · [Source index](data/sources.csv) |
| Sabong and VaWa | [Collection identities](data/sabong-collections.csv) · [Snapshot dates](data/snapshot-dates.csv) · [Tracker coverage](data/tracker-coverage.csv) |
| Original Git history | [Techbubble repositories](data/techbubble-repositories.csv) · [Scope commits](data/scope-history.csv) · [Source file pins](data/source-pins.csv) · [20 repository trees](data/repository-path-review.csv) |
| Protocol and contract records | [Releases](data/legacy-releases.csv) · [Rebase model](data/rebase-model.csv) · [Event signatures](data/event-signatures.csv) · [Deployment coverage](data/deployment-coverage.csv) |
| Reproducible opening evidence | [Proof data](data/opening-proofs.json) · [Block cross-check](data/block-crosscheck.json) · [Proof totals](data/proof-totals.csv) · [Supply calls](data/supply-reads.csv) |

From the root of a complete checkout, run the offline checks with Python 3.10 or later.

```sh
python -B checks/verify.py
```

The tests check the supplied evidence, calculations and file integrity. No wallet, credentials or transaction signing are needed.

## Corrections and related research

This is an independent historical review. Public announcements describe what was represented. A payment, entitlement, deployment or delivery requires its own record. We welcome conflicting evidence and corrections through [Issues](https://github.com/UNI-ASYNC/V1_VTRU/issues). Cite the question ID or report section, date, public source and the proposed correction. Keep account exports, credentials, identifying correspondence and restricted contributions out of public issues.

[Protocol transition history](https://github.com/UNI-ASYNC/vitruveo-v1-v2-history) · [Validator research](https://github.com/UNI-ASYNC/vitruveo-validator-report) · [Publication standards](https://github.com/UNI-ASYNC/vitruveo-independent-development/blob/9eb2f33c8e2a11d9e442901cf51aca514bbc2356/PUBLICATION-STANDARDS.md)
