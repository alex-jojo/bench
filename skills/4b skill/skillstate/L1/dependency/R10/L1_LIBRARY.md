# L1 Skill Library

## R10-001

The 'expand_account' action with work_order_id 'ledger-r10-training-13' failed, voiding the candidate. Immediate effect: 'candidate_voided' set to true, 'work_units' reduced by 1 (from 6 to 5), 'remaining_calls' decreased by 1 (from 6 to 5), and 'work_order_ended' marked as true. Available outputs remained ['base_worksheet', 'dictionary_attached', 'store_expanded']. Feedback indicated a process score of 0.25 and terminal task failure, suggesting missing prerequisites or repeated operations. The required output 'account_expanded' was not achieved, leading to voided processing.

## R10-002

The action 'expand_period' with work_order_id 'ledger-r10-training-11' failed as a candidate void, voiding the only candidate and ending the order. This occurred after applying the tool with the pre-call inventory of 5 work units and 6 remaining calls. The operation status was 'candidate_void', resulting in the removal of 'period_expanded' from available outputs, a decrease in work units to 4, and the end of the work order. The failure was recorded with a process score of 0.0 and a terminal task success of false, indicating no valid processing path was available for the required output 'period_expanded'.

## R10-003

The action 'index_accounts' with work_order_id 'ledger-r10-training-12' was voided due to missing prerequisite 'account_index'. Before the call, available_outputs included 'base_worksheet' and 'store_expanded'; after the call, 'account_index' was missing, and 'candidate_voided' was marked true. Resource costs: 1 work_unit and 1 remaining_call. Feedback: process_score 0.0, task_success false, with 'account_index' absent from initially_missing_outputs. The void occurred because the required output was not present in the starting_stock, leading to irreversible failure.

## R10-004

The action 'load_dictionary' with work_order_id 'ledger-r10-training-14' voided the candidate, reducing work_units from 6 to 5 and remaining_calls from 6 to 5. Available outputs remain ['base_worksheet', 'dictionary_attached', 'store_expanded'], but the operation status is 'candidate_void' due to irreversible failure. The required_output 'source_rows' is still missing, and the task failed with a process_score of 0.25, indicating incomplete processing of the deliverable.

## R10-005

The action 'map_lines' on work_order_id 'ledger-r10-training-15' and 'ledger-r10-training-16' resulted in 'candidate_void' due to missing prerequisites. Both cases had initially_missing_outputs including 'account_index' and 'dictionary_attached', which were required for the operation. The operation consumed 1 work_unit and 1 remaining_call, leaving 'account_expanded' and 'source_rows' as missing outputs. The void status was confirmed with 'candidate_voided': true, and 'work_order_ended': true. The failure was not due to resource depletion but missing required outputs, as evidenced by 'available_outputs' lacking 'account_index' and 'dictionary_attached' in both cases.

## R10-006

The action 'expand_account' was applied to nine work orders, adding 'account_expanded' and 'source_rows' to available_outputs in each case. This operation consumed one work unit and one remaining call per invocation, marking processing as completed in all instances. While some cases had low process scores (0.0-0.75), the immediate effect was consistent: two outputs were added, resources were reduced, and no failures were recorded. The tool's application directly enabled downstream processing by materializing account data and source rows, though publication outcomes varied across work orders.

## R10-007

The index_accounts tool was applied to establish the account_index output, adding it to available_outputs and reducing remaining_calls and work_units by 1 each time. This action successfully generated the required batch index linking source accounts to supplier records in 8/9 cases, with processing_completed status, while 1 case (R17) resulted in candidate_void due to subsequent aggregation failure. The account_index output became a shared prerequisite for 7 subsequent work orders, enabling mapped_rows and store_totals processing in 6 cases.

## R10-008

The action 'load_dictionary' was applied with work_order_id 'ledger-r10-training-06', adding output 'dictionary_attached' and reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The operation status was 'processing_completed' with no failures, confirming the dictionary attachment as a prerequisite for subsequent steps.

## R10-009

The action 'expand_period' was applied to seven work orders (R02, R03, R08, R10, R12, R18, R20), adding 'period_expanded' to available outputs in each case. Each call consumed 1 remaining call and 1 work unit, with 'processing_completed' status. Four work orders (R02, R03, R08, R10) successfully published 'period_expanded' as required_output, while R18 and R20 faced publication_rejected due to missing prerequisites. The 'period_expanded' output was confirmed in all seven cases, with no overlapping dependencies or resource conflicts. Immediate effects included added 'period_expanded' and reduced remaining calls/work units, with no output replacements or voids.

## R10-010

The 'expand_store' action was applied to seven work orders (R01-R18), each time adding 'store_expanded' to available outputs and consuming one work unit. The operation succeeded in all cases, with 'store_expanded' appearing in available_outputs for all seven cases. Work units decreased by 1 (from 7 to 6) and remaining calls decreased by 1 (from 9 to 8) in each case. However, one case (R18) failed publication, indicating a missing prerequisite despite successful processing. The immediate effect was the addition of 'store_expanded' in all seven cases, with no outputs removed. The action's success depends on the presence of 'base_worksheet' in starting_stock, which was confirmed in all cases.

## R10-011

The action 'map_lines' with work_order_id 'ledger-r10-training-05' processed source_rows into mapped_rows, removing 'source_rows' (pre-call count: 1) and adding 'mapped_rows' (pre-call count: 0). This consumed 1 remaining_call and 1 work_unit, resulting in processing_completed. The operation succeeded in 4/5 cases (R05, R06, R10, R20), but failed in R20 due to mismatched required_output 'source_rows' vs. produced 'mapped_rows'. The pre-call inventory confirmed 'source_rows' was present in all cases, while 'mapped_rows' was absent. The hypothesis: if 'source_rows' exists and 'mapped_rows' is not required, 'map_lines' will succeed, but if 'source_rows' is missing or 'mapped_rows' is required, it will fail.
