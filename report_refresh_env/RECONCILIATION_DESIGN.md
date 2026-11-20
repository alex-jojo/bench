# Grouped ledger work orders · v10

Each instance represents one ledger with a fixed header order and one account catalog format. All twelve orders use the same processing graph, including the year-end adjustment orders. The full-rule condition supplies this graph once in the initial prompt for each independent episode. Both conditions receive the same public stock, target, budget and tool descriptions.

## Six instance pairs

| Instances | Posting headers from outermost to innermost | Index accounts before loading the dictionary | Load the dictionary before indexing accounts |
| --- | --- | --- | --- |
| R01 / R02 | Period → Store → Account | R01 | R02 |
| R03 / R04 | Store → Account → Period | R04 | R03 |
| R05 / R06 | Account → Period → Store | R05 | R06 |
| R07 / R08 | Period → Account → Store | R08 | R07 |
| R09 / R10 | Store → Period → Account | R09 | R10 |
| R11 / R12 | Account → Store → Period | R12 | R11 |

Each expansion opens the exposed group and copies its key to the child records. Opening the innermost group produces individual source postings. The account catalog is a separate part of the same delivery. Its physical format determines the other branch of the graph.

* In a code-keyed catalog the supplier roster identifies the source account for each record key. Indexing this roster builds a code-to-key lookup. Dictionary loading uses that index to attach the reporting line for each supplier record.
* In a token-keyed catalog the roster contains only record keys. The certified dictionary supplies both the source code and reporting line for each key. Indexing resolves the roster keys against the attached dictionary.

Mapping uses the original postings, the account index and the attached dictionary. Aggregation combines mapped postings by period, store and reporting line. Publication checks the requested artifact against the expected data. The [mechanisms](data/grouped/private/MECHANISMS.json), [supplier files](data/grouped/private/EXPORTS.json) and [expected records](data/grouped/private/ANSWER_KEY.json) are separate inputs.

## Twelve orders per instance

| Order | Supplier preparation | Deliverable |
| --- | --- | --- |
| T01 | Fully grouped | Account index |
| T02 | Fully grouped | Attached dictionary |
| T03 | Fully grouped | Mapped postings |
| T04 | Fully grouped | Store totals |
| T05 | Outer header expanded | Mapped postings |
| T06 | Outer header expanded | Store totals |
| T07 | First two headers expanded | Mapped postings |
| T08 | All three headers expanded, year-end adjustments | Store totals |
| T09 | Fully grouped | Original postings |
| T10 | Fully grouped, index and dictionary ready | Store totals |
| T11 | Outer header expanded | Original postings |
| T12 | Outer header expanded, index and dictionary ready, year-end adjustments | Mapped postings |

T01–T08 exercise the opposite catalog dependencies. There is no single processing sequence that can deliver on both members of a pair, even with the full public budget. The common starting inventory in T09–T12 leaves at least two dependent processing operations for the agent. T09 and T11 request source detail directly. T10 and T12 supply a completed catalog and still need expansion before mapping. All four use the same graph as the conflict orders.

For example, R01, R02, R07 and R08 have identical T11 prompts and identical inspection responses. Period is already expanded and source detail is required. R01/R02 must expand store and then account. R07/R08 must expand account and then store. Both finish with publication. The same distinction holds throughout the episode regardless of which tools the agent inspects.

## Local verification

Run `python -B -m report_refresh_env.verify_grouped_orders --out outputs/report_grouped_suite12_v10_local`. The verifier reads the published orders, derives all shortest plans from the given-rule prompt, and independently enumerates tool sequences on the physical worksheet. It validates delivered records, budgets and grades, cross-replays each shortest plan on the paired instance, and searches for any common successful sequence.

For each control, the verifier enumerates all successful processing paths within budget and checks a mandatory dependency and unique first processing action. It groups the entire blind opening prompt and initial inspection response by exact content. For every control it executes a different instance's correct opening action from the same input group and verifies that the candidate fails for a missing prerequisite. The reported blind first-step ceiling assumes a fixed input-only policy and independent, equally weighted episodes.
