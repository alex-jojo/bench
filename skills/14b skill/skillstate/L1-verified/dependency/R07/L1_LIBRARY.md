# L1 Skill Library

## R07-001

The action `expand_account` with argument `work_order_id: ledger-r07-training-11` failed due to a missing prerequisite: the required output `account_expanded` was not present in the initial `available_outputs` (which included only `account_index`, `base_worksheet`, and `dictionary_attached`). This caused the operation status to become `candidate_void`, ending the work order and reducing `remaining_calls` by 1 and `work_units` by 1. The hypothesis: **A candidate_void occurs when the required_output (`account_expanded`) is absent from the initial inventory, and the action is applied before prerequisite outputs (e.g., `source_rows`) are generated.** The submission was rejected because the deliverable (`account_expanded`) was never completed, and the work order ended prematurely due to the voided candidate.

## R07-002

The action 'expand_store' was attempted with work_order_id 'ledger-r07-training-13', but failed due to a missing prerequisite. The immediate effect was 'candidate_void', marking the operation as voided and reducing remaining calls and work units. The available outputs before the call included 'base_worksheet', 'dictionary_attached', and 'period_expanded', but 'store_expanded' was absent, which is required for this operation. This failure aligns with the rule that applying an operation with a missing prerequisite voids the candidate. The hypothesis is that the absence of 'store_expanded' in the available outputs caused the 'candidate_void' status, as the operation could not proceed without it.

## R07-003

The action `index_accounts` with work_order_id `ledger-r07-training-12` was attempted but resulted in **candidate_void** due to missing prerequisites. Pre-call inventory included `available_outputs`: `account_expanded`, `base_worksheet`, `period_expanded`, `source_rows`, and `store_expanded`, but the required output `account_index` was absent. The operation consumed 1 work unit and 1 remaining call, ending the work order (`work_order_ended: true`). No outputs were added; `candidate_voided` was set to true. The failure likely stemmed from incomplete dependencies (e.g., missing `source_rows` or `account_expanded` mapping). Submission via `publish` was not triggered, as the deliverable `account_index` remained unfulfilled. Resource costs: `work_units` reduced by 1, `remaining_calls` by 1. Hypothesis: The operation failed because `index_accounts` required unmet prerequisites (e.g., unresolved `source_rows` or `account_expanded`), leading to irreversible voiding.

## R07-004

The action 'load_dictionary' with work_order_id 'ledger-r07-training-14' was attempted when 'dictionary_attached' was already present in available_outputs, making the operation redundant. This triggered 'candidate_void' status, ending the work_order. The pre-call inventory included 'base_worksheet', 'dictionary_attached', and 'period_expanded', but no new outputs were added. Resource costs reduced remaining_calls and work_units by 1 each. The failure stems from applying a completed operation, as 'dictionary_attached' was already established by starting_stock, violating the single-use processing rule. The hypothesis: Redundant application of 'load_dictionary' when 'dictionary_attached' was already present caused the void, preventing progress toward 'source_rows'.

## R07-005

The action 'map_lines' requires 'source_rows' as a prerequisite, confirmed by counterexamples where 'map_lines' succeeded only when 'source_rows' were present, generating 'mapped_rows' as output. Failures occur when 'source_rows' are absent, not due to missing 'mapped_rows' (which are products, not prerequisites). Uncertainty remains about other potential prerequisites like 'account_index' or 'dictionary_attached', but 'source_rows' presence is definitively critical. Inventory changes (e.g., 'source_rows' removed post-action) validate this rule. No counterexamples contradict 'source_rows' as necessary, though unobserved dependencies may exist.

## R07-006

The action 'expand_account' was applied when 'account_expanded' was missing from available_outputs, adding it to the worksheet while consuming 1 remaining_call and 1 work_unit. This succeeded in all cases where 'account_expanded' was a prerequisite for the required_output (e.g., 'account_expanded', 'store_expanded', 'source_rows', etc.), with no prior candidate_void or irreversible_failure. The immediate effect was adding 'account_expanded' to available_outputs, confirming the operation's success and enabling subsequent steps like 'expand_store' or 'map_lines' where required. Resource costs were consistently tracked, and the action was valid when 'account_expanded' was not already present, aligning with the rule that applying an operation with a missing prerequisite voids the candidate only if the operation was already performed.

## R07-007

The `index_accounts` action successfully generates the `account_index` output when the base_worksheet and dictionary_attached are present in the starting_stock. This operation consumes one remaining_call and one work_unit, adding `account_index` to available_outputs. The prerequisite inventory includes `base_worksheet` and `dictionary_attached`, confirmed by cases R04-R07, R10-R17, and R20. The immediate_effect is `processing_completed` with `account_index` added, and no resource depletion failures are observed. A hypothesis: `index_accounts` succeeds if `base_worksheet` and `dictionary_attached` are available, and resources (`remaining_calls`, `work_units`) are sufficient, producing `account_index` as the sole new output.

## R07-008

The action **load_dictionary** with `work_order_id` from `opening.initial.work_order_id` produces `dictionary_attached` when the base worksheet is present and the work_order_id matches the initial setup. This requires the base worksheet (confirmed in all cases) and consumes 1 call and 1 work unit. Immediate effects: `dictionary_attached` is added, `remaining_calls` and `work_units` decrement by 1. The counterexample shows a discrepancy where `remaining_calls` decreased by 3 instead of 1, but this likely reflects prior operations (e.g., `expand_period`) affecting resource limits, not the `load_dictionary` action itself. No outputs are removed, and processing completes without failure in all cases. The hypothesis holds: `load_dictionary` adds `dictionary_attached` when prerequisites are met, with consistent resource costs across cases.

## R07-009

The `expand_period` action, invoked with work_order_id, successfully produces `period_expanded` by adding it to available_outputs while decrementing remaining_calls and work_units by 1. Immediate_effect confirms processing_completion with no failures, but publication acceptance depends on subsequent steps (e.g., `expand_store` in R18). Hypothesis: `expand_period` succeeds when `period_expanded` is absent and prerequisites (e.g., `base_worksheet`) are present, but publication requires full fulfillment of the required_output (e.g., `store_expanded` in R18 was missing, causing rejection). Resource costs are consistent (1 call, 1 work unit), and outputs are isolated unless later steps depend on them.

## R07-010

The action `expand_store` succeeds if the pre-call inventory includes `account_expanded`, `base_worksheet`, and `period_expanded`. These three outputs are necessary prerequisites, as their absence (e.g., missing `account_expanded` in the counterexample) directly caused `candidate_void`. The operation consumes 1 call and 1 work unit, adding `source_rows` and `store_expanded` to available outputs. No other inputs or resource limits are required for success. Cases where these prerequisites are met but `account_expanded` is missing remain uncertain, though the counterexample confirms its necessity. Other outputs like `dictionary_attached` or `account_index` are not required for this step.`,`counts`:{"consistent":9,"contradicted":0,"unknown":0}}

## R07-011

The action `map_lines` successfully replaces `source_rows` with `mapped_rows` when `source_rows` is present, `mapped_rows` is absent, and `account_index` is present, consuming 1 work unit and 1 remaining call. This processing completes without failure in all cases where prerequisites are met, but publication acceptance depends on whether `mapped_rows` matches the `required_output`. Prerequisites include `source_rows` availability, absence of prior `map_lines` execution, and presence of `account_index`. Resource costs are consistent: -1 work unit and -1 remaining call. Publication outcomes vary independently based on deliverable alignment, not processing status alone.
