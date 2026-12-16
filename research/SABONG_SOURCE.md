# Where is the Sabong Evolution source?

[Sabong findings](SABONG.md) · [File inventory results](../data/sabong-source-check.csv) · [Repeat the check](../checks/sabong_paths.py)

**The strongest V1 lead is the original Vitruveo Scope history.** It shows how the dashboard classified a Sabong marketing address. It does not contain a verified source tree for the whole Sabong platform. We also identified four current collections and a fingerprint for the 2025 SEVO-X token code. These are separate evidence trails.

## V1 commits associated with techbubble

[GitHub associates techbubble with Nik Kalyani](../SOURCES.md#g1). The three changes below are attributed to that account in the public [Vitruveo Scope](https://github.com/Vitruveo/vitruveo-scope) history. All times are UTC. The same commits appear in the [preserved VTRU Scope history](../SOURCES.md#g9). Count them once.

| Date and commit | Change in the dashboard source | What it establishes |
|---|---|---|
| Jan 18, 2025 at 19:43:18 · [4d2bc38](../SOURCES.md#g2) | A new case recognized `0x2403077B6609AE13a7832A33e65271b981734d42`. The display used the label **SEVO Mktg**, the expected count rose from 14 to 15 and the variable entered the reserve sum. | This revision associated the address with Sabong marketing in a VTRU supply calculation. |
| Jan 18 at 19:49:31 · [1fe84c8](../SOURCES.md#g3) | The code added the matched index to the list of recognized balances. | The second change repaired the count logic six minutes and thirteen seconds later. It contains no payment record. |
| Jan 23 at 05:33:04 · [9b81d98](../SOURCES.md#g4) | The explicit address match and SEVO row were removed. The count returned to 14. The state variable still initialized to zero and remained in the reserve sum. | The source no longer populated that variable from the preceding match. This history cannot establish a transfer, control of the address or the production release time. |

The removed entry measured a balance used by the **VTRU supply dashboard**. The address is distinct from the SEVO contract, the SEVO-X token and its sale pool. Establish the amount and time by matching production deployment logs and same-height V1 balance reads, then inspect the transfers independently. The commits establish work on a specific integration. They leave authorship of the entire game, order system and reward engine unresolved.

## The 2025 SEVO-X source fingerprint

The public [Cyberscope report](../SOURCES.md#g7) dated March 5, 2025 identifies the same BSC contract as [PinkSale](../SOURCES.md#s1). Page labeled 6 (seventh PDF page) gives a test for any source copy recovered later.

| Field | Reported value |
|---|---|
| Network and contract | BSC · `0x26f6448253fdf3883f9510c3b119a8bfdac069ff` |
| Main file | `contracts/SEVOX.sol` |
| SHA-256 for that source file | `4d59669cd7a8c788f1937f7d3e1855fc3ac87daf3ee7c79dc43794cadd632a79` |
| Compiler | `v0.8.17+commit.8df45f5f` with 200 optimizer runs |
| Reported token parameters | 18 decimals and 1 billion units of SEVO-X at review |
| SHA-256 for the audit document | `eaa0259bbaed754a428ac917d69da6390a62bcd2a0cd1698dd63ce7b98bb5775` |

The audit repository publishes a report. The checksum identifies the expected bytes of a particular file. A source match would still require its dependencies, build settings, deployed bytecode, proxy history and correct chain. The token’s reported supply, an offering allocation and the Vitruveo native supply measure different things. We could not independently retrieve the full verified source through the explorer or Sourcify during this review.

## Where the source search led

- **Techbubble.** The [56-repository public inventory](../data/techbubble-repositories.csv) records root README checks and GitHub references. The exact path README.md was readable for 45. Eleven were unresolved at that path. The [Hashdle repository](https://github.com/techbubble/hashdle) mentions Vitruveo. [Xibit information](https://github.com/techbubble/xibit-info) is a landing page. Other links in indexed Techbubble files point to tools and examples, including [Buildstarter](https://github.com/techbubble/buildstarter), [FlightSurety](https://github.com/techbubble/flightsurety) and a [DappStarter reference](https://github.com/trycrypto/dappstarter-lerna). We found no direct public link from these to the Sabong service.
- **Names and organizations.** Search terms included Retruvio, Retruveo, Sabong Evolution, Sabong Studios, SabongEvo, SEVO-X, known contract addresses and service domains. Neither spelling of Retruvio yielded a matching public repository in the searches. We followed Vitruveo, XibitApp, Decentology and related source references. A missing search result can reflect indexing, a renamed organization or access restrictions.
- **Archived contract sources.** The original Vitruveo/vtru-contracts URL returned 404. The [public copy](../SOURCES.md#t2) contains a registry and a chain-1490 deployment manifest that match the archived Git objects. Its [September 2025 commit](https://github.com/blablablasealsaresoft/vtru-contracts/commit/c0b4b66e2f73c7f4544609593d10b312115d3086) is attributed to techbubble. The tree contains Vortex, VIBE, VERSE and VTRU source. The reviewed registry and manifest did not identify Sabong, SEVO or the Cockpit.
- **History versus current files.** [222 distinct commit records](../data/scope-history.csv) span January 5, 2024 to November 21, 2025 in the preserved Scope copy. We searched commit messages and read selected changed files. The index records the first match among SEVO, Sabong, Vortex, AIWARS, Hatchling and Cockpit. The [20 public file trees](../data/repository-path-review.csv) include the settings, contract, Scope, studio, bridge and game leads. We searched paths case-insensitively for Sabong, SEVO at a word end, Hatchling, SEVO-X, SabongEvo, Cockpit, SEVOX, SEPER and S3U. Those file-name checks alone would have missed the January dashboard changes.
- **Collection sources.** A [third-party registry](../SOURCES.md#g6) and [direct collection reads](../data/sabong-collections.csv) identify the Partner NFT, permits, studio units and hatchlings. A repository that lists an NFT for trading can be independent of its issuer.

The public indexes are bounded by their commit, account access and review date. No private repository listing, contributor correspondence, personal account linkage or third-party source archive is included. Unknown ownership and incomplete coverage remain open.

## Separate later game project

The public [Unity project named Sabong Evolution](https://github.com/manumitgame/Sabong-Evolution) is excluded as evidence of the original V1 implementation. Its visible commits postdate the V1 period. The publisher relationship remains unverified.

## Public repository check on December 16, 2026

The public repository search used Sabong Evolution, Sabong Studios, sabongevo, SEVO-X and related identifiers. Searches also considered the public-facing domain and the SEVO and SEVO-X contract addresses. The results are limited to indexed, accessible material. We examined both listed branch heads of the named candidate.

| Branch and pinned commit | Commit date UTC | Files | C# files | C# under Assets/Scripts | Matching file paths |
|---|---|---:|---:|---:|---:|
| [main · a1012b18](https://github.com/manumitgame/Sabong-Evolution/tree/a1012b18f8006444d3d3056b6bdf7616dda3d27d) | Jul 13, 2026 | 2,062 | 158 | 46 | 0 |
| [dev · 3bcfe43f](https://github.com/manumitgame/Sabong-Evolution/tree/3bcfe43f3e95f334ae46e4534d1369cdbe095ed1) | Aug 6, 2026 | 3,136 | 339 | 63 | 0 |

The [Unity project settings](https://github.com/manumitgame/Sabong-Evolution/blob/a1012b18f8006444d3d3056b6bdf7616dda3d27d/ProjectSettings/ProjectSettings.asset) name the product. The [game scripts](https://github.com/manumitgame/Sabong-Evolution/tree/3bcfe43f3e95f334ae46e4534d1369cdbe095ed1/Assets/Scripts) include character selection, gameplay and online rooms. The [main launcher](https://github.com/manumitgame/Sabong-Evolution/blob/a1012b18f8006444d3d3056b6bdf7616dda3d27d/Assets/Scripts/Network/Launcher.cs) and [dev launcher](https://github.com/manumitgame/Sabong-Evolution/blob/3bcfe43f3e95f334ae46e4534d1369cdbe095ed1/Assets/Scripts/Network/Launcher.cs) show Unity and Fusion session code.

We checked both complete recursive file-name lists and selected files. The search covered Vitru, SEVO, Hatchling, Cockpit, blockchain, Web3, EARN, wallet, NFT, staking and the Solidity, JavaScript and TypeScript extensions listed in the script. Zero matches means these patterns did not occur in the paths. Code inside another file, a compiled dependency, an external service or a different repository could still perform those functions. The two visible commits do not date the underlying work.

The CSV records the SHA-256 of the sorted UTF-8 file paths with one LF after each path. This checks the path list, while the commit pins refer to content. No third-party game code, media, user settings or binaries are redistributed here.

## What would establish the platform connection?

| Component | Evidence that would connect a repository to the service |
|---|---|
| Game client and content | Production release identifier, original publisher attestation, build record and artifact hash |
| Cockpit and Burn-Proof Wallet | Front end, daily BTC data source, job version, rule history and dated contract map |
| SEVO, wSEVO, SEVO-X and staking | Chain-specific implementations, compiler and deployment records, matching runtime bytecode and upgrade timeline |
| EARN, EFT, credits and S3U | Published service versions, order schema, eligibility and payout code, migration rules and settlement reconciliation |
| Hatchlings, Permits, Partners and Eggs | Contract registry, metadata version, mint or hatch logic, game entitlement mapping and redemption ledger |

These components may have separate owners and repositories. A credible identification needs a link from a V1 deployment to a precise source revision. A matching title or similar game mechanic is insufficient. Submit public repository, release or contract references through [Issues](https://github.com/UNI-ASYNC/V1_VTRU/issues).
