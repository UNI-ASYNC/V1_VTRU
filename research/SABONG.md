# Sabong Evolution and Sabong Studios

[Overview](../README.md) · [Original source search](SABONG_SOURCE.md) · [Snapshot schedule](SNAPSHOTS.md) · [Questions](OUTSTANDING_QUESTIONS.md#burn-proof-wallet-and-cockpit)

**The Burn-Proof Wallet promotion and the staking update describe distinct benefits.** The April material described protection for SEVO in an existing wallet. An August notice described the staking APR plus net BTC multiplier gains at maturity. Neither supplies the complete daily calculation or an individual settlement record. The order systems, Folio units and NFT benefits have additional rules.

## 1. Find the original Burn-Proof terms

| Evidence | What was offered or described | What has to be recovered |
|---|---|---|
| [April 8 Cockpit posts](../SOURCES.md#w1), [second post](../SOURCES.md#w2), [public channel](../SOURCES.md#e4) and [guide](../SOURCES.md#w3) | An existing wallet’s SEVO was presented as protected. The promotion referred to dual multipliers. | First dated terms, wallet enrollment, effective time, protected baseline, effect of a down day and policy after a sale or transfer. |
| [August 4 staking update, mirrored](../SOURCES.md#e5) | Stakers were told they could receive the Vitruveo APR and net BTC multiplier gains at maturity. The notice pointed to daily contract tracking. | Original notice, effective stake cohorts, historical proxy and implementation, getter or update history and sample maturity statement. |
| [Historical SEVO explorer reference](../SOURCES.md#w4) | The notice pointed to `0x2A34059DF3D60B1864f10F10492746bd26d3D24a` and referred to an interface entry by number. | Pin the ABI and implementation at the relevant height. Displayed method numbers can change. |
| [VaWa’s capture schedule](../SOURCES.md#va1) | December 31 records for wSEVO and SEVO claims, and a January 6 category for SingleStaker. | Contract mapping, raw fields, same-height replay, actual payment receipts and the approved migration treatment. |

The April material is the earliest Cockpit promotion identified in this review. The original sale agreement may have different dates or conditions. Specifically test whether protection applied to an opening floor, prior peak, running index or designated balance. Test one negative BTC day, one recovery, one transfer, one wrap and one stake entry. A daily update frequency alone cannot say whether daily gains add, compound or offset previous losses.

### Reconcile one position

1. **Identify the position.** Separate chain, contract, stake ID, owner changes, original principal, effective start, maturity, lock and applicable rule version. Match wrapper mint or burn to the transfer that funded the position.
2. **Reconstruct the eligible balance each day.** Record the UTC boundary, qualifying units, deposits, withdrawals, conversions, BTC source and factor, floor rule and precision. Leave a missing factor unresolved. Substituting zero can change the result.
3. **Rebuild APR separately.** For a confirmed simple rate use eligible principal × annual rate × eligible time divided by the documented year length. For compound mode record each dated addition once. Establish the stop condition at expiry before extending accrual.
4. **Test the BTC element.** Determine whether the contract already reflected the gain in rebased units or in a separate claim. Match credited and paid amounts to the relevant period. Adding an embedded gain a second time overstates a claim.
5. **Close by asset.** For each denomination, carry forward opening unpaid amounts plus newly earned credits, less confirmed payouts and accepted offsets. Keep return of principal separate. A dashboard label, submitted claim and settled transfer may describe three stages of one item.

A defensible amount needs the daily series, eligibility rule, exact payout asset, signed cutoff and transfer history. Until then, the balance due remains undetermined. A displayed unclaimed amount can still be useful as a dated comparison.

## 2. SEVO-X on BNB Smart Chain

The [PinkSale listing](../SOURCES.md#s1) names the SEVO-X token `0x26f6448253fdF3883f9510C3b119a8BFdaC069FF` and pool `0x777474A41d426650992D88b235949765cbBB4830`. It described a one-to-one relationship to SEVO and a dual rebase. Backing and actual bridge flows require a separate match. The listing shows **Canceled** for the scheduled February 21 to March 14, 2025 UTC window.

| Listing or calculation | Amount | Interpretation |
|---|---:|---|
| Offered | 16,000,000 SEVO-X | Presale inventory |
| Presale and proposed listing rates | 20 and 18 SEVO-X per USDT | Apply the first rate to presale figures |
| Soft and hard caps | 200,000 and 800,000 USDT | Minimum and maximum targets |
| Displayed contributions | 53,919.952 USDT | 26.959976% of soft cap and 6.739994% of hard cap |
| Implied allocation | 1,078,399.04 SEVO-X | Displayed contributions × 20 |
| Calculated remainder | 14,921,600.9600 SEVO-X | Offer less implied allocation |
| Displayed unsold | 14,921,600.9606 SEVO-X | Difference of 0.0006 SEVO-X, consistent with limited display precision |
| Proposed liquidity | 7,344,000 SEVO-X | 800,000 × 51% × 18. The listed lock was 540 days after the pool ended. |

The displayed amount sits 146,080.048 USDT below the soft cap. It cannot establish the amount retained by the issuer, the final net received by buyers or whether liquidity was actually created. Reconcile each contribution to a refund, pending right, replacement, fee or unresolved balance. Trace the cancellation transaction and remaining token inventory. Separately prove the origin of any earlier SEVO-X stakes. An existing position need not originate from this sale.

[Reproduce the arithmetic](../checks/verify.py) · [Token source evidence](SABONG_SOURCE.md)

## 3. EARN, EFT and program changes

| Dated description | Offer represented | Open test |
|---|---|---|
| [May 9, 2025 · episode 8](../SOURCES.md#e1) | 0.83% daily over 180 days, split evenly between VTRU and SEVO, with a 180-day lock and 10% monthly releases. Separate 25% USDT referral commission. | Identify the buyer’s order version, valuation date, lock clock and actual release transfers. |
| [May 16 · episode 9](../SOURCES.md#e2) | The description uses daily USDT wording and refers to an immediate referral commission. | Did USDT denote the unit of account, the payout asset, a new version or only one kind of payment? |
| [May 23 · episode 10](../SOURCES.md#s4) | EARN Folio of Tokens (EFT) linked purchases to units. A weekly Turn Pool route retained units. A burn after 180 days was described as a route to a proportional liquidity share. | Identify funding, eligible units, burn receipt, calculation time, pool value and paid amount. A unit count alone has no fixed redemption value. |
| [July updates, mirrored](../SOURCES.md#e5) · [accrual lead](../SOURCES.md#e9) · [S3U lead](../SOURCES.md#e10) | Accrued earnings were associated with Folio and studio ownership language. | Identify the issuing entity, financial instrument, unit register, entitlement, transfer terms and distributions. A token name cannot establish corporate equity. |
| [August 15 · episode 22](../SOURCES.md#s5) · [episode feed](../SOURCES.md#e3) | EARN 2.0 promoted six-month growth, studio units, Folio and additional benefits. The episode listing and a year in its description require reconciliation. | Obtain the actual launch notice and establish whether earlier orders continued, rolled over or reset. |
| [October 15 · mirrored update](../SOURCES.md#e5) | Purchases using Deal Credits were described as automatically converting to a 270-day EARN 3 offer with a 150% figure. | Match each eligible purchase to a replacement order, conversion authority, commencement date, maturity and actual redemption. Determine whether SSCRED was covered. |

At a simple **0.83% × 180**, the stated rate gives **149.4%**. Exactly 150% over the same period would require 0.833333…% daily. On a hypothetical 100-unit purchase, a gross 150% multiple gives 150 back, while a 150% gain plus principal gives 250. These are alternative readings. No ledger here settles which reading applied. Keep a referrer’s commission, an EFT redemption, a studio unit and an order payout in separate columns.

## 4. Partner NFTs, Eggs, Hatchlings and licenses

The [public collection index](../SOURCES.md#g6) supplied a lead for three collections. We checked four names and symbols independently using read-only collection metadata on December 16, 2026. The [observations](../data/sabong-collections.csv) give the token IDs used. The calls did not identify a historical block. The dates below refer to [VaWa’s schedule](SNAPSHOTS.md).

| Symbol | Collection returned | Contract | VaWa date in 2026 |
|---|---|---|---|
| SEP | Sabong Evolution Partner NFT | `0x97336ac0c0Ba1b5B4CaE5D3ed65714cdE1c86B5c` | Jan 1–3 |
| S3U | Sabong Studios Share Units | `0x047aeA572c510ecE553151E0dAa4fd84AC69928E` | Jan 1–3 |
| SHAT | Sabong Evolution Hatchling | `0x855b9fa4bb3af6d5947552830ea09f74d3f6d620` | Jan 4–5 |
| SEPER | Sabong Evolution Permits NFT | `0xef2fd0bebde06ca8121d8c86ee2a8df4015480d0` | Jan 4–5 |

**SEP and SEPER are different collections.** The metadata links the current labels to Partner and Permit NFTs. The historical issuer, qualifying owner, enforceable rights and payments need separate records.

- **Partners and passes.** Identify the primary issuer and any reseller, contract and ID, original purchase terms, transferability, activation date, related revenue or access benefit and last distribution. Keep Rooster Passes separate until a mapping is documented.
- **Eggs.** A [repost referring to Seeka](../SOURCES.md#e7) is a lead. Confirm whether the item was a token, game entry, prize or redemption code. Link acquisition to any hatch, burn or resulting SHAT. A themed promotion alone cannot establish a common issuer.
- **Hatchling Hold’em.** [Mirrored materials](../SOURCES.md#r5) describe matching NFTs as a prize condition. A [channel notice](../SOURCES.md#e5) lists 1,500, 2,000 and 2,500 USDT tiers, a 5,000 USDT jackpot and a 5,000 USDT pool. The three tiers total 6,000. They may be alternatives, capped or drawn in separate rounds. Obtain the rules, winner records and paid receipts before aggregating any liability.
- **Other programs.** Obtain dated terms for Cockstarter, Flash Farm, Sabong Studios Credits, game bonuses and any invitation-only benefits. Resolve whether each used a transferable asset or an internal credit and who could honor it after closure.

## 5. Records that would resolve the largest gaps

The [29 core Sabong questions](OUTSTANDING_QUESTIONS.md#burn-proof-wallet-and-cockpit) cover protection, SEVO-X, EARN, collectibles and revisions, plus [QX07–10](OUTSTANDING_QUESTIONS.md#additional-checks). For each program, the highest-value evidence is the versioned offer and its deployed implementation, followed by a matched payment, accrual and settlement history. A public source revision for the original system remains outstanding. [See the source investigation](SABONG_SOURCE.md).
