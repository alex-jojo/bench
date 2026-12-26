# L1 Skill Library

## R05-001

The action `expand_period` failed due to unmet dependencies, not the absence of `period_expanded` in initial inventory. Counterexamples confirm it generates `period_expanded` during execution, contradicting the prerequisite claim. The true failure likely stemmed from missing inputs (e.g., `account_index`), resource limits (e.g., insufficient work units), or incorrect tool ordering (e.g., `expand_period` executed before `index_accounts`). The required_output `period_expanded` is produced by the action itself, not a pre-existing input. Uncertainty remains about whether other prerequisites (e.g., `base_worksheet`, `account_index`) were unmet or if tool ordering caused the failure, as these factors were not consistently observed across cases.

## R05-002

The action `expand_store` with work_order_id `ledger-r05-training-13` was attempted but resulted in `candidate_void` due to missing prerequisites. **Prerequisites**: The operation required `source_rows` (unavailable in starting_stock) and likely `mapped_rows` (not yet produced). **Immediate effect**: `candidate_voided` became true, `work_order_ended` was set to true, and `remaining_calls`/`work_units` decreased by 1. **Inventory**: Before the call, available outputs included `account_expanded`, `account_index`, and `base_worksheet`, but `source_rows` and `mapped_rows` were absent. **Hypothesis**: The void occurred because `expand_store` depends on `source_rows` (unavailable) and/or `mapped_rows` (unproduced), which were not present in the pre-call inventory. The tool order prioritizes `map_lines` before `expand_store`, but the latter was applied prematurely, violating dependency constraints.

## R05-003

The `index_accounts` action's failure with `candidate_void` when redundantly applied depends on the worksheet's prior state, not redundancy alone. Counterexamples show it can succeed, adding `account_index` without voiding, suggesting prerequisites like existing `source_rows` or unconflicted outputs may determine outcomes. Required outputs such as `mapped_rows` or `store_totals` remain uncertain as prerequisites. Resource costs and status changes (`candidate_voided`, `work_order_ended`) are inconsistently reported, with work units unchanged post-failure. Publication relies on unverified outputs, leaving dependencies unresolved. The revised rule acknowledges redundancy isn't a definitive cause, as similar calls with differing inputs (e.g., existing `source_rows`) yield varied outcomes. No single condition fully explains the failure, and direct dependencies remain uncertain.

## R05-004

The action `load_dictionary` with argument `work_order_id: ledger-r05-training-12` was applied when `dictionary_attached` (the required_output) was absent from the initial available_outputs. This triggered `candidate_void` because the operation lacked a prerequisite (the dictionary was not yet attached). The immediate effect replaced `available_outputs` (removing `account_expanded`, `base_worksheet`, etc.) and set `candidate_voided: true`, `work_order_ended: true`, while decrementing `work_units` and `remaining_calls`. The hypothesis: `load_dictionary` failed due to missing `dictionary_attached` in the pre-call inventory, which is required for the operation to succeed.

## R05-005

The action `map_lines` was applied without required prerequisites, leading to `candidate_void`. Pre-call inventory lacked `source_rows` (R15) or `account_index` (R16), which are necessary for mapping. Immediate effect: `candidate_voided` set to true, `work_units` and `remaining_calls` decremented, and `work_order_ended` triggered. The operation failed due to missing inputs, not resource depletion, as `work_units` remained above zero. No outputs were added; existing outputs like `account_expanded` and `period_expanded` persisted but did not satisfy the required `store_totals` deliverable.

## R05-006

The action 'expand_account' with argument bindings {"work_order_id": "ledger-r05-training-XX"} successfully produced output 'account_expanded' by adding it to available_outputs, consuming 1 remaining_call and 1 work_unit. This action was prerequisites-free in all cases, as 'account_expanded' was initially missing but not required until after processing. The immediate effect consistently added 'account_expanded' while decrementing resources, with no output removals or failures recorded. Processing status was 'processing_completed' across all 7 cases, enabling subsequent steps like 'publish' when required_output was met.

## R05-007

The action `index_accounts` was executed with the argument `work_order_id` from the opening initial value. The immediate effect was `processing_completed`, adding the output `account_index` to available outputs, while reducing `remaining_calls` by 1 and `work_units` by 1. This occurred across four cases (R06, R09, R11, R16), where the prerequisite `base_worksheet` was always present, but `account_expanded` was missing in R11. The hypothesis is that `index_accounts` succeeds when `base_worksheet` is available, regardless of `account_expanded`, though this may require further validation.

## R05-008

The action `load_dictionary` was executed with the argument `work_order_id` bound to `opening.initial.work_order_id`. Immediate effect: `dictionary_attached` was added to `available_outputs`, while `remaining_calls` and `work_units` each decreased by 1. Processing completed successfully across all cases, confirming that the prerequisite of a missing `dictionary_attached` was resolved. Resource costs were incurred as expected (1 call, 1 work unit), and no failures were recorded. The hypothesis is that `load_dictionary` succeeds when the worksheet lacks `dictionary_attached` and sufficient resources remain, as evidenced by consistent additions of `dictionary_attached` and decremental resource tracking across all cases.

## R05-009

The action `expand_period` successfully adds the output `period_expanded` to the worksheet when executed, consuming one call and one work unit. This operation is effective regardless of missing prerequisites like `account_expanded` or `dictionary_attached`, as evidenced by consistent `processing_completed` status across cases (e.g., R02, R03, R08). The immediate effect includes adding `period_expanded` to `available_outputs`, decrementing `remaining_calls` and `work_units` by 1. Prerequisites appear limited to avoiding prior execution of the same operation and sufficient resource availability (work_units ≥ 1). No explicit dependencies on other outputs are enforced in the observed cases.

## R05-010

The action `expand_store` completes successfully only when `account_expanded`, `base_worksheet`, and `period_expanded` are all present in `available_outputs`. This is supported by consistent examples where these prerequisites existed alongside `work_order_id` and sufficient resources, resulting in `source_rows` and `store_expanded` being added. The counterexample confirms that missing any prerequisite (e.g., `period_expanded`) causes `candidate_void`, even if others are present. Resource limits and tool order do not override this dependency. The rule remains uncertain for cases where prerequisites are unobserved or when multiple conditions could apply.

## R05-011

The `map_lines` action successfully transformed `source_rows` into `mapped_rows` by assigning reporting lines, consuming one call and one work unit. Prerequisites included `source_rows` in available_outputs and adherence to the tool order. The operation completed without voiding the candidate, adding `mapped_rows` and removing `source_rows`. Resource costs were deducted, and the status was `processing_completed`. Hypothesis: The presence of `source_rows` and correct tool sequencing enabled successful mapping, aligning with observed outcomes where `mapped_rows` were accepted upon publication except in cases where the required output mismatched (e.g., R20).
