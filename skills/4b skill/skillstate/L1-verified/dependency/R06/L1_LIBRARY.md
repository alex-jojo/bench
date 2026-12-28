# L1 Skill Library

## R06-001

The action 'expand_period' with work_order_id 'ledger-r06-training-11' failed as the required output 'period_expanded' was already processed by the supplier, voiding the candidate. Immediate effects: 'candidate_voided' and 'work_order_ended' were set to true, 'work_units' decreased by 1 (from 5 to 4), and 'remaining_calls' dropped to 5. Available outputs remained ['account_index', 'base_worksheet', 'dictionary_attached'], but 'period_expanded' was missing, causing the operation to fail. Resource costs: 1 work unit consumed. Feedback: process_score 0.0, terminal task_success false.

## R06-002

The action 'expand_store' was called with work_order_id 'ledger-r06-training-13', but it resulted in 'candidate_void' due to prior processing of the store key. This voided the only candidate, ending the work order. Immediate effects: work_units decreased by 1 (from 6 to 5), remaining_calls dropped to 5, and 'work_order_ended' and 'candidate_voided' flags were set. Available outputs remained ['account_expanded', 'base_worksheet', 'dictionary_attached'], but the required 'store_expanded' output was not materialized. The operation failed because the prerequisite (store key) was already processed, leading to a terminal task failure with process_score 0.25 and terminal.terminal.task_success false.

## R06-003

The action 'index_accounts' was called with work_order_id 'ledger-r06-training-12', resulting in a 'candidate_void' status. Pre-call available_outputs included ['account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'], while 'account_index' (required_output) was missing, leading to voiding. Resources: remaining_calls decreased by 1 (from 6→5), work_units decreased by 1 (from 5→4). The operation failed due to missing prerequisite 'account_index', confirmed by pre-call inventory. Hypothesis: absence of 'account_index' in starting_stock (initially_missing_outputs) directly caused the void, as no alternative path exists to generate it. Cross-feedback confirms this in 9 counterexamples, where 'account_index' was missing pre-call and voided. No contradictions found. Uncertainty remains if 'account_index' could be generated during processing, but rules state missing prerequisites void candidates permanently. The condition holds: 'account_index' must be present in starting_stock for 'index_accounts' to succeed.

## R06-004

The action 'load_dictionary' with work_order_id 'ledger-r06-training-14' was applied, but it voided the candidate due to a repeat operation. The dictionary was already attached (starting_stock includes 'dictionary_attached'), so reapplying the tool caused the candidate to be invalidated. This resulted in 'candidate_void' status, with work_units reduced by 1 and remaining_calls decreased to 5. The available_outputs remained ['account_expanded', 'base_worksheet', 'dictionary_attached'], but the operation is now voided, preventing further processing.

## R06-005

The action 'map_lines' on work_order_id 'ledger-r06-training-15' and 'ledger-r06-training-16' resulted in 'candidate_void' due to missing prerequisite 'account_index' (both cases had 'account_index' absent in available_outputs). Immediate effects: 'candidate_voided' set to true, 'work_units' reduced by 1, and 'remaining_calls' decreased by 1. Outputs present before processing: 'account_expanded', 'base_worksheet', 'dictionary_attached', 'period_expanded' (R15) and 'account_expanded', 'base_worksheet', 'dictionary_attached', 'period_expanded', 'source_rows', 'store_expanded' (R16). The failure stems from unresolved dependencies on 'account_index' (required for mapping), which was not present in either case. Hypothesis: 'account_index' must be resolved before 'map_lines' can succeed, as its absence directly causes candidate voiding in both scenarios.

## R06-006

The 'expand_account' action, when applied to work orders with the 'work_order_id' parameter, consistently adds 'account_expanded' to available outputs, reduces remaining calls by 1 (from 9 to 8) and work units by 1 (from 7 to 6), and achieves 'processing_completed' status with no failures. It directly fulfills the required_output 'account_expanded' in 5 cases, but publication outcomes (accepted/rejected) depend on subsequent steps. One case shows a null prediction despite the action's success, and another case has unknown status. The action's effect is reliable, but uncertainty remains about when predictions may be omitted without affecting output. No counterexamples exist, but two instances lack clear resolution, leaving unobserved cases open. The revised rule confirms the action's consistency but preserves uncertainty about prediction-null scenarios.

## R06-007

The 'index_accounts' action was applied across multiple work orders (R04-R20), adding 'account_index' to available outputs in all cases. It consumed 1 work unit and reduced remaining calls by 1 each time. While successful in cases R04, R05, R06, R10, R15, R20, it resulted in 'candidate_void' in R17 due to missing prerequisites or resource constraints. Pre-call inventory (e.g., 'account_index' in R17) and arguments (work_order_id) predict operation status. A hypothesis: if 'account_index' is missing in pre-call state, 'index_accounts' fails unless 'dictionary_attached' is present.

## R06-008

The 'load_dictionary' action was executed for work_order_id 'ledger-r06-training-06', adding 'dictionary_attached' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The action succeeded with 'processing_completed', confirming the dictionary attachment as a prerequisite for subsequent steps like 'map_lines' and 'publish'. The output 'dictionary_attached' is now present, aligning with the required_output for case R06. No errors or missing prerequisites were recorded, though feedback scores varied (0.25, 0.5, 0.0, 0.33). The immediate effect validates the dictionary's presence, enabling downstream processing for reporting-line mapping.

## R06-009

The action 'expand_period' with work_order_id 'ledger-r06-training-02' added 'period_expanded' to available_outputs, consuming 1 work unit and 1 remaining call. This materializes the period key for deliverable 'period_expanded' (required_output), aligning with the 'Period handoff' target. The operation status was 'processing_completed' across all 7 cases, with 'period_expanded' consistently present in available_outputs after the call. The immediate effect included adding 'period_expanded' and reducing work_units from 7 to 6, while remaining_calls decreased from 9 to 8 in each case. No failures were recorded for this operation across the 7 instances.

## R06-010

The action 'expand_store' was executed for work_order_id 'ledger-r06-training-03', adding 'source_rows' and 'store_expanded' to available_outputs while reducing remaining_calls by 1 and work_units by 1. This operation successfully materialized the store key on records, completing processing without failure. The immediate effect confirmed the addition of these outputs, aligning with the required deliverable for 'store_expanded' in this case. No subsequent publication was recorded for this order, but the operation's success is evidenced by the unchanged candidate_voided status and no irreversible failure flags.

## R06-011

The action 'map_lines' with work_order_id 'ledger-r06-training-05' removed 'source_rows' and added 'mapped_rows', reducing remaining_calls by 1 and work_units by 1. Immediate effect: 'source_rows' is removed from available_outputs, 'mapped_rows' is added, and operation_status is 'processing_completed'. Pre-call inventory included 'source_rows' in available_outputs, and the action's parameters (work_order_id) matched the required target for 'mapped_rows'. Testable hypothesis: The presence of 'source_rows' in pre-call inventory and the use of 'map_lines' with the specified work_order_id predict the processing completion and output transformation.
