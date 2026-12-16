# VLOX, Vortex, VERSE and AI Wars

[Overview](../README.md) · [Source register](../SOURCES.md) · [Questions QF1–5, QA1 and QA5](OUTSTANDING_QUESTIONS.md#vlox-and-the-film-offer)

**The public records reviewed do not establish how much was raised for a film or what a specific buyer was promised.** The V1 dashboard directly connected Vortex to the AIWARS name in July 2025. The missing link is a dated offer connecting the two to a defined production obligation.

## What can be located

| Record | What it supports | What remains open |
|---|---|---|
| [VLOX promotion](../SOURCES.md#f1) and [overlapping mirror](../SOURCES.md#f2) | The handles VLOXstudios and StudioPurdy appear in ecosystem material. | Locate the original vlog, posting time and timecoded words, sale page and publisher. Reposts may have a common source. |
| [Vortex registry entry](../SOURCES.md#t2) and [opening proof](../data/opening-accounts.csv) | The address `0xABA06E4A2Eb17C686Fc67C81d26701D9b82e3a41` had code at successor genesis. | Identify the historical implementation and its V1 sales, allocations and claims. |
| [Collection lookup](../data/vortex-observation.json) | A December 16, 2026 read for ID 1 returned Vortex, symbol VTX, and NFT metadata. Ownership returned unknown. | A later lookup cannot date a V1 mint or demonstrate the rights sold. An unknown result does not establish destruction. |
| [VaWa](SNAPSHOTS.md) | The January 15 inventory includes Vortex and VERSE. AIWGEN and SHARDS appear among supported labels. | Determine whether any of these represented an AI Wars interest. A symbol resemblance is insufficient. |
| [January 2024 sales release](../SOURCES.md#p8) | Combined Booster and Super Booster receipts were reported by the issuer. | No production-specific allocation is identified. Keep movie funding unquantified. |

## What changed from Vortex to AIWARS

The [preserved Scope history](../data/scope-history.csv) records a [June 2, 2024 Vortex NFT change](https://github.com/blablablasealsaresoft/vtru-scope/commit/bd102805bf36efcb8e87e62234338ba79ca0e82f) and a [July 5 change referencing VIBE counts](https://github.com/blablablasealsaresoft/vtru-scope/commit/65ba2db709996bd92f5457f62f3d1eb620a620a9). In [Vortex World](../SOURCES.md#g11), the client refers to the same Vortex address and queries owners by rarity.

On July 25, 2025, [a change by techbubble](../SOURCES.md#g5) renamed the Vortex asset page to AIWARS, changed navigation and replaced static card graphics with animated files. The [new page](../SOURCES.md#g15) retained Vortex reads and the [configuration](../SOURCES.md#g14) still named the address above. This is evidence of a change in how the existing asset was presented. The diff contains no buyer election, assignment of film rights or evidence of a new mint. The [separate 2026 website](../SOURCES.md#g16) cannot substitute for a V1 offer.

## Why a mint count cannot establish sales

In the [preserved September 2025 Vortex source](../SOURCES.md#g10), the public route takes USDC using a fixed price of 25,000,000 base units, or **25 USDC** at six decimals. The partner route calls the mint for up to five tokens and records the remainder as owed. The administrative route also increments the sold counter. Neither of those latter paths shows the same buyer USDC collection in that function. A separate payment could exist upstream. A sold counter multiplied by 25 therefore cannot establish cash receipts.

The partner route permits the address labeled VEO in the [registry](../SOURCES.md#t2). Follow that contract’s receipts and the implementation in force for each period. Verify that the source actually ran before applying its terms to a historical sale.

## Follow a Vortex order

The archived interface contains `mintPublic`, `mintPartner`, `mintAdmin`, `mintAdminOwed`, `mintOwed` and `getTokensOwed`. Identify the method used for each transaction. An administrative grant may have no corresponding sale. The [event table](../data/event-signatures.csv) supplies the signature hashes. A matching log and verified receipt are needed to establish that an event occurred.

1. **Recover the offer.** Preserve the URL, author, upload time, timestamped excerpt, exact item, price, rights, prerequisites, planned distribution and remedy. Distinguish a film, trailer, game, production service, streaming access and revenue participation.
2. **Reconcile payment.** Link a dated receipt to its order, seller, network, transaction, currency, net recipient and any refund. Exclude gifts, test activity, batch transfers and secondary resales from original sales totals.
3. **Separate quantity and token ID.** `VortexOwed` records a buyer and quantity. `VortexMinted` identifies a buyer and token ID. Follow `Transfer` events by ID. Do not add an owed quantity to a later mint that fulfilled it.
4. **Trace replacements.** `TokenSwapped` carries the owner, burned IDs, replacement ID and rarity. Follow each lineage once. For VERSE, compare unit additions and transfers with custody of the NFT itself.
5. **Test delivery.** Match each promised milestone to dated production files, credits, third-party invoices, screeners, finished release, distribution records or buyer access. Record partial performance, plan changes, cancellations and refunds alongside the original promise.

## What would change the finding?

A dated V1 checkout or vlog can establish the offer. Buyer receipts and identified collection accounts can establish paid amounts. A production agreement or allocation ledger can establish an earmark. Delivery records can demonstrate full or partial fulfillment. Missing material leaves those questions unresolved. Neither an allegation of non-delivery nor a claim of completion is established by the collection name.

[Additional purchase and replacement questions](OUTSTANDING_QUESTIONS.md#additional-checks) · [Return to the historical review](V1_REVIEW.md)
