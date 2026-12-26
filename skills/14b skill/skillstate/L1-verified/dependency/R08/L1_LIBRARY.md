# L1 Skill Library

## R08-001

The action `expand_account` with argument `work_order_id: ledger-r08-training-11` failed with status `candidate_void` due to missing prerequisite `account_expanded` (required_output). Immediate effect: `candidate_voided` and `work_order_ended` became true; `available_outputs` were cleared (previously: `account_index`, `base_worksheet`, `dictionary_attached`). Resource costs: 1 call, 1 work unit. Hypothesis: The operation voided because `account_expanded` was not present in `starting_stock` or derived outputs, and `expand_account` depends on unmet prerequisites.

## R08-002

The action `expand_store` with argument `work_order_id`:ledger-r08-training-13 failed due to missing prerequisite `store_expanded` in available outputs. Immediate effect: `candidate_voided` became true, `work_order_ended` became true, `remaining_calls` decreased by 1 (from 6→5), and `work_units` decreased by 1 (from 6→5). No outputs were added; `store_expanded` was required but absent. The operation consumed a call and work unit without producing the needed output, ending the order prematurely. Hypothesis: Absence of `store_expanded` in available outputs (confirmed in state_diff) caused the `candidate_void` status, as the tool requires an exposed store group to expand.

## R08-003

The void status from `index_accounts` occurs only when `source_rows` is absent, as all counterexamples with successful completions had `source_rows` present, even when `dictionary_attached` was missing. This confirms `source_rows` is a necessary prerequisite, while `dictionary_attached` is not required. Uncertainty remains about untested dependencies (e.g., `account_expanded` or `mapped_rows`), but no evidence supports their involvement. The revised rule: `index_accounts` voids if and only if `source_rows` is absent, with all other dependencies being optional or unverified. No contradictions exist in the examples, and `dictionary_attached`’s absence does not prevent completion.

## R08-004

The action `load_dictionary` was executed with the argument `work_order_id` set to `ledger-r08-training-12`. The immediate effect was `candidate_void`, voiding the only candidate and ending the work order. Pre-call inventory included `available_outputs` such as `account_expanded`, `base_worksheet`, `period_expanded`, `source_rows`, and `store_expanded`, but `dictionary_attached` (the required output) was absent. Resource costs: `remaining_calls` decreased by 1, and `work_units` decreased by 1. The failure likely stemmed from missing prerequisites, as `dictionary_attached` was not present in the initial `starting_stock` or available outputs. Hypothesis: The operation failed because the account dictionary was not attached, rendering `load_dictionary` inapplicable, and no prior processing completed the required output.

## R08-005

The `map_lines` action was applied without the required `source_rows` input (R15) or after a prior completion (R16), causing `candidate_void`. This voided the work order, ending it and reducing remaining calls and work units. No new outputs were added; `mapped_rows` was not generated, and existing outputs like `source_rows` (in R16) were irrelevant to the failure. The operation's status was set to `candidate_void`, reflecting an invalid or redundant action.

## R08-006

The action `expand_account` with argument `work_order_id` successfully added `account_expanded` to available_outputs, consuming 1 call and 1 work unit. This operation completed with status `processing_completed` across all cases, requiring prerequisites like `base_worksheet` (present in starting_stock) and no conflicting prior operations. The hypothesis is that `expand_account` reliably generates `account_expanded` when called with a valid work_order_id and sufficient resources, provided `base_worksheet` is available and no prior expansion exists.

## R08-007

The action `index_accounts` successfully generates the `account_index` output when executed with the base worksheet available, consuming one work unit and one call. This operation is independent of the work order's required output and does not require other starting stocks like `source_rows` or `account_expanded`, as evidenced by cases where it succeeded even when these were absent. The immediate effect is the addition of `account_index` to available outputs, with no removals, and a decrement in remaining calls and work units. The hypothesis is that `index_accounts` succeeds if the base worksheet is present and the operation has not been previously applied, regardless of other starting stock components.

## R08-008

The action `load_dictionary` with argument `work_order_id` was executed across multiple cases, consistently producing `processing_completed` with the output `dictionary_attached` added to `available_outputs`. This consumed 1 call and 1 work unit, reducing `remaining_calls` and `work_units` by 1. The operation succeeded when `work_order_id` was provided and `starting_stock` included `base_worksheet` and `account_index` (as in R04, R05, etc.), though `dictionary_attached` was not initially present. A testable hypothesis: **If `work_order_id` is valid and `starting_stock` contains `base_worksheet` and `account_index`, then `load_dictionary` will add `dictionary_attached` to `available_outputs` and decrement `remaining_calls` and `work_units` by 1.** Cases where `dictionary_attached` was missing initially (e.g., R05, R10) still succeeded, confirming the operation's dependency only on `work_order_id` and base worksheet state.

## R08-009

The action 'expand_period' was executed with the argument binding {"work_order_id": "ledger-r08-training-XX"} (XX varies by case). Immediate effect: 'period_expanded' was added to available_outputs, remaining_calls decreased by 1, and work_units decreased by 1. Operation status: 'processing_completed' in all cases. Prerequisites: base_worksheet was present in starting_stock, and no prior 'expand_period' operation had been applied. Resource costs: 1 call and 1 work unit consumed. The required_output for the work order (e.g., 'period_expanded', 'account_expanded', etc.) was not yet fulfilled by this action alone, but 'period_expanded' was successfully generated. No failures recorded for this specific action across cases, though later publication outcomes (e.g., R18's 'publication_rejected') depended on additional steps.

## R08-010

The `expand_store` action successfully adds `source_rows` and `store_expanded` to available outputs, consuming 1 call and 1 work unit. Immediate success depends on the required_output being `store_expanded` (e.g., R03, R08) or other prerequisites like `dictionary_attached` (R19). Publication acceptance occurs only if the required_output is present and matches the deliverable, while missing required outputs (e.g., `dictionary_attached` in R19) or incomplete processing (R20) lead to rejection. Hypothesis: `expand_store` completes processing if prerequisites are met, but publication succeeds only when the required_output is explicitly fulfilled and matches the target deliverable. The counterexample shows `dictionary_attached` may be a necessary prerequisite in some cases, but its absence in other successful examples introduces uncertainty about its universality.

## R08-011

{"action": "map_lines", "arguments": {"work_order_id": "ledger-r08-training-XX"}, "prerequisites": {"available_outputs": ["source_rows", "account_index"]}, "immediate_effect": {"added": ["mapped_rows"], "removed": ["source_rows"], "resource_costs": {"remaining_calls": -1, "work_units": -1}}, "operation_status": "processing_completed", "hypothesis": "The map_lines action succeeds when source_rows and account_index are present, replacing source_rows with mapped_rows while consuming one call and work unit."}
