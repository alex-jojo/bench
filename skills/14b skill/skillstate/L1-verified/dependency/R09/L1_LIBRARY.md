# L1 Skill Library

## R09-001

The action `expand_account` was attempted with work_order_id `ledger-r09-training-13`, but it resulted in `candidate_void` due to missing prerequisites. Before the call, available outputs were `account_index`, `base_worksheet`, and `store_expanded`, but `account_expanded` (the required_output) was absent. The operation consumed 1 work unit and 1 remaining call, ending the work_order. The hypothesis is that `expand_account` failed because the exposed account group required for expansion was not available, as `account_expanded` was not yet generated and no prior operation ensured its presence. The immediate effect included `candidate_voided: true`, `work_order_ended: true`, and `available_outputs` unchanged (no new outputs added).

## R09-002

The action `expand_period` failed due to a missing prerequisite, not the absence of `period_expanded` in `available_outputs`. Counterexamples show that prerequisites depend on exposed groups (e.g., unexposed period group) or prior outputs like `account_expanded` or `mapped_rows`, not the output itself. The hypothesis conflated output presence with prerequisites. Required conditions include exposed period groups and completed prior steps, not merely `period_expanded` availability. Uncertainty remains about unobserved prerequisites, but the failure likely stemmed from unexposed groups or missing dependencies, not `period_expanded` absence alone.

## R09-003

The failure of `index_accounts` with status `candidate_void` remains uncertain due to conflicting evidence. While some examples show `index_accounts` succeeding without `dictionary_attached` or `mapped_rows`, others suggest missing `dictionary_attached` caused failure, creating ambiguity. The operation produced `account_index` in cases where prerequisites were unmet, indicating they may not be strictly required. However, `source_rows` were unfulfilled in the original case, though their absence isn’t universally tied to failure. The exact dependency remains unresolved, as counterexamples contradict strict necessity claims for `dictionary_attached` or `mapped_rows`, leaving prerequisites uncertain.

## R09-004

The action `load_dictionary` with argument `work_order_id: ledger-r09-training-12` failed due to a missing prerequisite: the required output `dictionary_attached` was not present in the initial `starting_stock` or available outputs. This caused the operation to be marked as `candidate_void`, ending the work order and reducing `work_units` by 1 and `remaining_calls` by 1. The hypothesis is that the absence of `dictionary_attached` in the pre-call inventory (confirmed by `initially_missing_outputs` containing it) directly triggered the `candidate_void` status, as the tool requires this output to function. The immediate effect replaced `available_outputs` with a missing `dictionary_attached` and marked `work_order_ended: true`.

## R09-005

The `map_lines` action voids when `source_rows` is absent, as shown by counterexamples where its presence allowed completion. The original hypothesis incorrectly linked `mapped_rows` as a prerequisite, but `mapped_rows` is an output, not an input. The critical prerequisite is `source_rows`, which must exist pre-call. When `source_rows` was present, `map_lines` produced `mapped_rows` and consumed `source_rows`, confirming the dependency. Cases where `source_rows` was missing (e.g., initial work order) caused voids, aligning with this rule. Uncertainty remains about whether other unobserved factors (e.g., resource limits) could also void `map_lines`, but the evidence strongly supports `source_rows` as the sole required input.

## R09-006

The action `expand_account` with argument `work_order_id` was applied when `account_expanded` was in `initially_missing_outputs` and `starting_stock` included `base_worksheet`. This required the worksheet to have `base_worksheet` and no prior `account_expanded`. The immediate effect added `account_expanded` and `source_rows` to `available_outputs`, reduced `remaining_calls` by 1, and decreased `work_units` by 1. The operation status was `processing_completed` in all cases, confirming successful expansion of account groups. Resource costs were minimal (1 call, 1 work unit), and no failures were recorded due to missing prerequisites or repeated operations.

## R09-007

The action `index_accounts` was executed with the prerequisite that the worksheet contained the `base_worksheet` and other starting stock elements (e.g., `source_rows` in some cases). The immediate effect was adding `account_index` to available outputs, consuming one work unit and one remaining call. The operation succeeded (`processing_completed`) in all cases, confirming that the base worksheet and required source data were present. The hypothesis is that `index_accounts` requires the `base_worksheet` and any source rows explicitly listed in starting_stock to generate `account_index`, which was absent in initially_missing_outputs but added post-processing. Resource costs were consistent: one work unit and one call deducted per execution.

## R09-008

The `load_dictionary` action successfully attaches the account dictionary if the base worksheet and account index are present in starting_stock, consuming one call and work unit. Observed successes align with this, but a counterexample shows failure when the account index is missing, invalidating the universal success claim. The prerequisite is the account index's presence, not just the base worksheet. Publication acceptance depends on subsequent steps, not this action. Uncertainty remains about cases with missing account index but unobserved failures.

## R09-009

The action `expand_period` with argument `work_order_id` was applied across multiple cases, adding `period_expanded` to available outputs and consuming one call and one work unit. Immediate effects included successful processing (`processing_completed`) in all cases, but publication outcomes varied: accepted in R02, R03, R08, R10, and rejected in R18, R20. The hypothesis is that `expand_period` succeeds when prerequisites like `store_expanded` are present (evident in R02, R03, etc.), but publication fails if the required output (e.g., `account_expanded` in R18) remains unmet. Pre-call inventory (e.g., `store_expanded`, `account_index`) and tool order constraints (e.g., `expand_period` before `expand_account`) determine whether the deliverable is accepted or rejected.

## R09-010

The action `expand_store` with argument `work_order_id` from `opening.initial.work_order_id` was applied when `store_expanded` was missing from `available_outputs`. Prerequisites included the absence of `store_expanded` and the presence of `base_worksheet` in `starting_stock`. Immediate effect: added `store_expanded` to `available_outputs`, reduced `remaining_calls` and `work_units` by 1. In 6/7 cases, this succeeded (operation_status: `processing_completed`), but in R18, later publication failed due to missing `account_expanded`. Hypothesis: `expand_store` completes when `store_expanded` is unproduced and `base_worksheet` is present, consuming 1 call and 1 work unit, but publication depends on subsequent steps like `expand_account` or `map_lines`.

## R09-011

The action 'map_lines' requires 'source_rows' in available outputs and replaces it with 'mapped_rows', consuming one call and one work unit. Immediate effect: 'source_rows' is removed, 'mapped_rows' is added, and resource counts decrement. Prerequisites include 'source_rows' presence and unspent work units. Operation status is 'processing_completed' when successful, with no irreversible failure.
