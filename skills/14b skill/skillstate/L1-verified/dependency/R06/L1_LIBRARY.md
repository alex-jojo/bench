# L1 Skill Library

## R06-001

The absence of `period_expanded` in pre-call inventory did not cause `candidate_void`, as counterexamples show `expand_period` successfully generated it even when initially missing. The original failure likely stemmed from another missing required output (e.g., `source_rows` or `store_expanded`), not `period_expanded`. Hypotheses linking `candidate_void` to `period_expanded` absence are contradicted by cases where `expand_period` completed despite its absence. Uncertainty remains about which specific deliverable was unmet in the original case, as multiple required outputs could independently trigger failure. The revised rule: `candidate_void` occurs when a required deliverable (not necessarily `period_expanded`) is unmet, and the action cannot produce it. Direct dependencies remain uncertain without explicit evidence of which output was missing.

## R06-002

The action `expand_store` was attempted with work_order_id `ledger-r06-training-13`, but failed with status `candidate_void` due to missing prerequisites. Before the call, available outputs included `account_expanded`, `base_worksheet`, and `dictionary_attached`, but `store_expanded` (the required_output) was absent. The operation consumed 1 work unit and 1 remaining call, marking `candidate_voided` and ending the work_order. The failure likely stemmed from an incomplete inventory of store-related data, as `expand_store` requires an exposed store group not present in the worksheet. No outputs were added or removed, and the work_order_ended flag was set to true. Resource costs: 1 work unit and 1 call consumed. The hypothesis is that the missing store group in the worksheet caused the `expand_store` operation to void the candidate.

## R06-003

The action `index_accounts` was attempted with the argument `work_order_id`:ledger-r06-training-12. The immediate effect was `operation_status`:candidate_void, ending the work order. Prerequisites included available outputs:account_expanded, base_worksheet, period_expanded, source_rows, store_expanded, but missing inputs like dictionary_attached (required for indexing) and possibly completed operations. The void occurred due to a repeated or invalid operation, depleting remaining calls and work units. The hypothesis: `index_accounts` failed because `dictionary_attached` was absent, a prerequisite not met, or the operation was already performed, rendering it void.

## R06-004

Recognizing that applying the `load_dictionary` tool when the `dictionary_attached` output is already present voids the candidate, as the operation is single-use and cannot be reapplied. The immediate effect was setting `candidate_voided` to true, decrementing `work_units` and `remaining_calls`, and ending the work order. The action's failure stemmed from a redundant operation on an already attached dictionary, which is not a valid prerequisite for achieving the required `source_rows` output.

## R06-005

The action `map_lines` fails when `source_rows` is missing, as seen in work_order_id `ledger-r06-training-15` (no `source_rows` available) and succeeds when `source_rows` is present, as in the counterexample where `source_rows` was available and `mapped_rows` was added. The prerequisite is `source_rows`, not `mapped_rows`, which is the output. The failure in R15 stemmed from missing `source_rows`, while R16's success relied on its presence. The `mapped_rows` output is produced by `map_lines` but not required as a prerequisite. Resource limits and work order binding were not the cause, as `work_units` and `remaining_calls` were sufficient. The required_output `store_totals` depends on `mapped_rows` via `aggregate`, but `map_lines` itself only needs `source_rows`. Uncertainty remains about whether other prerequisites (e.g., `account_index`) might indirectly affect `map_lines`, but direct dependencies are confirmed as `source_rows`.

## R06-006

The action `expand_account` was executed with the argument `work_order_id` set to the respective ledger ID. This operation successfully added the output `account_expanded` to the worksheet, consuming one call and one work unit. The immediate effect included adding `account_expanded` to available outputs, decrementing `remaining_calls` by 1 and `work_units` by 1. The operation status was `processing_completed` in all cases, confirming the prerequisite of missing `account_expanded` in the initial inventory. The hypothesis is that `expand_account` succeeds when `account_expanded` is absent, as evidenced by the consistent addition of this output and resource deductions across all cases.

## R06-007

The action **index_accounts** was executed with the argument binding `work_order_id` set to the respective ledger ID (e.g., `ledger-r06-training-04`). This operation required the presence of `base_worksheet` and `dictionary_attached` in the initial `available_outputs` (confirmed in 7/9 cases). The immediate effect was **processing_completed**, adding `account_index` to `available_outputs` and decrementing `work_units` and `remaining_calls` by 1. Resource costs were consistent across cases: 1 work unit and 1 call consumed. No failures occurred; all instances of `index_accounts` succeeded, confirming that the prerequisite inputs (`base_worksheet`, `dictionary_attached`) and tool order placement (5th in listed_tool_order) enabled the operation. The hypothesis: When `index_accounts` is called with `base_worksheet` and `dictionary_attached` present, it produces `account_index` and consumes 1 work unit and 1 call, regardless of other missing outputs like `mapped_rows` or `source_rows`.

## R06-008

The action `load_dictionary` with `work_order_id` consistently adds `dictionary_attached` when the worksheet contains a base worksheet and the dictionary is not already attached, regardless of other missing outputs like `source_rows` or `period_expanded` (R06, R09, R11, R16). A counterexample shows that if `dictionary_attached` is already present, the action fails with `candidate_void`, confirming the prerequisite is the absence of the dictionary. Variations in `starting_stock` or `required_output` do not override this condition. The success depends solely on the base worksheet's presence and the dictionary's absence, with no reliance on other factors. Resource limits or repeated processing are not implicated here. The hypothesis is validated by consistent outcomes and the counterexample, leaving no uncertainty about the required conditions.

## R06-009

The action `expand_period` was applied when `period_expanded` was missing from `available_outputs`. Prerequisites included the presence of `base_worksheet` (and sometimes `dictionary_attached` or `account_expanded` in starting_stock) but not `period_expanded`. Immediate effect: `period_expanded` was added to `available_outputs`, with `remaining_calls` and `work_units` each reduced by 1. Operation status was `processing_completed` in all cases. Hypothesis: Applying `expand_period` when `period_expanded` is absent adds it to `available_outputs`, consumes 1 call and 1 work unit, and succeeds if `base_worksheet` is present and no prior `expand_period` operation exists. Resource costs: 1 call, 1 work unit. No failures observed in this bucket.

## R06-010

The action `expand_store` with argument bindings `{"work_order_id": "ledger-r06-training-XX"}` added outputs `source_rows` and `store_expanded` to the worksheet, consumed 1 remaining call and 1 work unit, and succeeded with status `processing_completed`. This operation was prerequisites-free in all cases, as `source_rows` and `store_expanded` were initially missing from `available_outputs`. The immediate effect enabled subsequent deliverables (e.g., `publish` for `store_expanded`, `mapped_rows`, or `source_rows`) by fulfilling required outputs. No failures occurred, and resource costs were consistent across cases. The hypothesis: `expand_store` reliably generates `source_rows` and `store_expanded` when invoked on a worksheet lacking these outputs, provided sufficient work units and remaining calls exist.

## R06-011

The action 'map_lines' requires 'source_rows' in available_outputs and no prior execution of 'map_lines' to succeed. It replaces 'source_rows' with 'mapped_rows', consumes 1 work unit and 1 call. Immediate effect: 'source_rows' removed, 'mapped_rows' added. Publication acceptance depends on 'mapped_rows' matching the required_output (e.g., R05-R07, R10). In R20, 'source_rows' was erroneously removed despite being the required_output, causing publication rejection. Hypothesis: 'map_lines' succeeds if 'source_rows' exists and required_output is 'mapped_rows'; otherwise, publication fails if required_output ≠ 'mapped_rows' (e.g., R20). Resource costs: -1 work unit, -1 call.
