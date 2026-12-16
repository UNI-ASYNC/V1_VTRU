# What VaWa preserved

[Overview](../README.md) · [VaWa’s published schedule](https://www.vawa.xyz/notes#vitruveo-snapshots) · [Date table](../data/snapshot-dates.csv) · [All supported entries](../data/tracker-coverage.csv)

**VaWa reports a series of extracts across six date windows.** Its own notes warn that the records may predate the final ledger state. The schedule is public. The notes reviewed on December 16, 2026 did not provide a chain-wide balance file, per-asset block hashes or a signed migration manifest. This release publishes a dated index of that disclosure.

## Published dates

| Date as listed | Assets or positions identified by VaWa |
|---|---|
| Dec 30, 2025 | CoreStake, shown as VTRU Staked |
| Dec 31, 2025 | WVTRU, wSEVO, VUSD.1, USDC, USDT, V3DEX, VITEX, UGAIN, wPOL, SEVO claims and NFT ownership |
| Jan 1–3, 2026 | LibStaker positions, VITDEX, VShare, VMonsters, VNFTz, S3U and SEP |
| Jan 4–5, 2026 | Hatchlings (SHAT), POD licenses, SEPER and VITDEX LP |
| Jan 6, 2026 | SingleStaker positions |
| Jan 15, 2026 | Native VTRU, VTRO, VIBE, VERSE and Vortex |

The dates retain the provider’s precision. VaWa did not specify a time zone or one day per item within a range. The [successor chain’s first dated block](CHAIN_EVIDENCE.md) falls inside this period. A January extraction date alone cannot identify whether the data came from a live old chain, a historical query, a preserved database or the successor. Obtain the chain identity and block used for each call.

## What the colors and dates mean

[VaWa](../SOURCES.md#va1) says it resumed live reads for most assets in 2026. It identifies SEVO as an example where current reads are unavailable. Its interface marks frozen values in blue and disables transfers and refresh for those values. A page visited in December 2026 can therefore mix a historical amount with newer readings. A date on a comparison selector can refer to an earlier dashboard scan.

[VaWa’s details page](../SOURCES.md#va3) documents CSV export where the download icon appears. Save the unedited export, time of retrieval, precise card name, selected network and data status. Keep holder records confidential. Aggregate summaries can include multiple wallets. Resolve each row by full address and position identifier before calculating any total. Never treat a blank row as zero.

## How far the schedule reaches

We transcribed the [12 supported categories](../SOURCES.md#va2) into **84 entries**. They include external networks, NFTs, positions and repeated symbols on different chains. The separate schedule has **29 named items or classes**. We used only exact labels or clear spelling and network equivalents for a date match.

| Match in the coverage table | Count | Interpretation |
|---|---:|---|
| Named in schedule | 14 | The displayed label matches directly. |
| Label normalized | 7 | Includes VTRU vs native VTRU and capitalization differences. Check the contract for each row. |
| Possible family only | 3 | UGAIN, VITEX and WSEVO Single Staker may map to January 6. A contract list is required. |
| Claims only | 1 | The December 31 SEVO entry refers to claims. It does not date every SEVO balance or accrual. |
| No specific schedule match | 59 | Includes other chains and unsupported mappings. This count cannot establish omissions from migration. |

A generic NFT ownership line cannot supply a precise date for every collectible when named collections have other dates. VaWa lists **EARN, EARN3 Early, EFT, SEVO-X, SSCRED, Rooster Passes, SHARDS and AIWGEN** as supported. It gives no dedicated date for those labels in the snapshot section. **SEP** and **SEPER** have separate time ranges. **VUSD.1** has an explicit date while **VUSD** does not. Preserve the labels until their contracts are identified.

## What this changes for Sabong

Start with the December 31 wSEVO balance and SEVO claims as two records. Locate the relevant staking contract and determine whether January 6 covers it. Reconcile deposits, withdrawals, rewards, multiplier updates and claims between those reads. A wrapper balance could fall because a stake was funded. Adding the earlier balance to the later stake can count that transfer twice.

For each asset, reconcile the snapshot forward or backward to one accepted V1 height. Retain credits, debits, rebases, conversions and claims separately. Compare that reconstructed amount with the successor opening credit and exception file. A time gap is an investigation target. A monetary shortfall requires a matched ledger.

[Six questions for the data custodian](OUTSTANDING_QUESTIONS.md#vawa-extraction-and-coverage) · [Sabong investigation](SABONG.md) · [Asset register](../data/asset-register.csv)
