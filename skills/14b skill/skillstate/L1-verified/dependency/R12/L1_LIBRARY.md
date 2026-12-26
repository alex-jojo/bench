# L1 Skill Library

## R12-001

The action `expand_period` was attempted with the prerequisite that `account_expanded` was available (confirmed in pre-call inventory). However, the required output `period_expanded` was not present, leading to immediate failure with `candidate_void`. This voided the work order, reduced `remaining_calls` and `work_units` by 1, and left `available_outputs` unchanged. The hypothesis: `expand_period` failed because `period_expanded` was not yet generated, and no prior operation completed it. The required_output `period_expanded` was absent, ruling out successful publication.

## R12-002

The failure of `expand_store` stemmed from missing prerequisites, not the absence of `store_expanded` itself. Counterexamples show `expand_store` succeeded when `account_expanded` was present, even if `store_expanded` was initially absent. This indicates `account_expanded` is a necessary prerequisite, not `store_expanded`. The original hypothesis conflated output generation with input requirements. The correct condition is that `expand_store` requires `account_expanded` in `available_outputs` to proceed, as its absence voids the candidate. Other prerequisites, like `account_index` or `dictionary_attached`, were present but insufficient without `account_expanded`. The revised rule clarifies that `account_expanded` must be available before `expand_store` can complete, resolving inconsistencies in the initial claim.

## R12-003

The action `index_accounts` results in `candidate_void` only if `account_index` is already present in the available outputs, rendering the operation redundant. When `account_index` is absent, the operation completes successfully, adding it to the worksheet. Counterexamples show that missing prerequisites like `dictionary_attached` do not prevent success, but prior completion of `index_accounts` (via existing `account_index`) causes voiding. The key prerequisite is the absence of `account_index` in the inventory before the action. If present, the operation is voided; if absent, it proceeds. This explains why the original attempt failed (due to redundant processing) while other cases succeeded (due to missing `account_index`).

## R12-004

The action 'load_dictionary' was attempted with work_order_id 'ledger-r12-training-12', but it resulted in 'candidate_void' due to missing prerequisites or an invalid state. The required output 'dictionary_attached' was not produced, and the operation status was marked as irreversible failure. The available outputs before the call included 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', and 'store_expanded', but 'dictionary_attached' was absent. The operation consumed one work unit and reduced remaining calls by one, ending the work order. The failure likely stemmed from an unmet prerequisite, such as the absence of the account dictionary or an incompatible worksheet state, preventing successful attachment. This aligns with the rule that applying an operation with a missing prerequisite voids the candidate.

## R12-005

The action `map_lines` voids when `source_rows` are absent, as evidenced by cases where missing `source_rows` (R15) or incomplete aggregation (R16) caused voids. Counterexamples show `map_lines` succeeds with `source_rows` present, producing `mapped_rows` and consuming `source_rows`. Required prerequisites are `source_rows` (necessary) and `account_index` (present in examples). Uncertainty remains about whether other prerequisites like `account_expanded` or `store_expanded` are implicitly required but untested. The void occurs only when `source_rows` are missing, not when `mapped_rows` are absent, as `mapped_rows` are outputs, not prerequisites.

## R12-006

The action `expand_account` was executed with the argument `work_order_id` set to the respective ledger ID (e.g., `ledger-r12-training-01`). This added the output `account_expanded` to the worksheet, consumed 1 work unit, and reduced remaining calls by 1. The operation status was `processing_completed` in all cases, with no outputs removed. Resource costs were consistent: `work_units` decreased by 1, and `remaining_calls` decreased by 1. Deliverable acceptance (via `publish`) occurred separately, with outcomes like `publication_accepted` or `publication_rejected` depending on post-processing state, but the immediate effect of `expand_account` was uniformly successful. The required output `account_expanded` was confirmed present before submission in cases where it was needed, though `publication_rejected` in R18 indicated a later failure unrelated to this step.

## R12-007

The action `index_accounts` with argument `work_order_id` from `opening.initial.work_order_id` successfully produced `account_index` in all cases (R06, R09, R11, R16), adding it to `available_outputs` and consuming 1 work unit and 1 remaining call. Prerequisites included the base worksheet and possibly implicit dependencies (e.g., `account_expanded` in R06). No failures occurred, though `account_index` was not initially present in starting_stock for R11 and R16. The operation status was `processing_completed` in all instances, confirming its validity across varying initial states.

## R12-008

The action `load_dictionary` consistently produces `processing_completed` when `base_worksheet` and `account_index` are present in starting_stock, adding `dictionary_attached` to the worksheet while reducing `remaining_calls` and `work_units` by 1. All observed cases included these prerequisites, confirming their necessity but leaving uncertainty about outcomes if they are absent. No failures occurred, and no counterexamples were found, though one case had a `null` prediction for `processing_completed`. The operation’s success depends on the presence of `base_worksheet` and `account_index`, with no evidence of alternative conditions or exceptions. Resource limits and work order constraints were not triggered in observed cases.

## R12-009

The action `expand_period` was executed with the argument `work_order_id` sourced from `opening.initial.work_order_id`, successfully adding `period_expanded` and `source_rows` to `available_outputs`. This consumed 1 work unit and 1 remaining call, with `processing_completed` status. Prerequisites included valid `work_order_id` and sufficient resources (work_units ≥ 1). The hypothesis: `expand_period` succeeds when called with a valid work_order_id and available resources, producing `period_expanded` and `source_rows`, reducing `remaining_calls` and `work_units` by 1. Cases like R19 show that post-processing steps (e.g., `publish`) may fail independently due to missing outputs like `dictionary_attached`, but `expand_period` itself was not the cause.

## R12-010

The action `expand_store` with argument `work_order_id` successfully added `store_expanded` to available outputs, consuming 1 remaining call and 1 work unit. This processing completed without failure in all cases, but publication outcomes varied: accepted when required outputs like `source_rows` or `period_expanded` were fully materialized (e.g., R02, R03, R08, R10), but rejected when prerequisites like `mapped_rows` or `store_totals` were missing (e.g., R18, R20). The immediate effect was consistent (added `store_expanded`), but deliverable acceptance depended on subsequent steps and complete inventory of required outputs.

## R12-011

The action 'map_lines' was executed with the argument 'work_order_id' set to the respective ledger ID. Prerequisites included the presence of 'source_rows' and absence of 'mapped_rows' in available_outputs. Immediate effect: 'source_rows' was removed, 'mapped_rows' added, remaining_calls decreased by 1, and work_units decreased by 1. Resource costs: 1 call and 1 work unit. Hypothesis: If 'source_rows' is present and 'mapped_rows' is absent, 'map_lines' will complete, replacing 'source_rows' with 'mapped_rows' while consuming resources.
