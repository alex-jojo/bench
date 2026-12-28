# L1 Skill Library

## R03-001

The action 'expand_account' with work_order_id 'ledger-r03-training-11' resulted in 'candidate_void' due to missing prerequisites. Pre-call outputs included 'account_index', 'base_worksheet', and 'dictionary_attached'. The operation voided the candidate, ending the work_order with 'work_order_ended': true, 'candidate_voided': true, and 'work_units': 4. The required output 'account_expanded' was not achieved, leading to a failed submission. Immediate effect: 'operation_status' is 'candidate_void', with no new outputs added or removed. Hypothesis: The absence of 'account_expanded' in pre-call inventory (initially_missing_outputs) confirms the prerequisite failure, predicting the void status.

## R03-002

The action 'expand_period' with work_order_id 'ledger-r03-training-13' resulted in 'candidate_void' due to missing prerequisites. The operation voided the candidate, reducing remaining_calls to 5, work_units to 5, and setting work_order_ended to true. Available_outputs remained ['base_worksheet', 'dictionary_attached', 'store_expanded'], but 'period_expanded' (required_output) was not materialized. The failure aligns with feedback showing a process_score of 0.25 and task_success as false, indicating the required output was unmet despite available tools.

## R03-003

The action 'index_accounts' was called with work_order_id 'ledger-r03-training-12', resulting in 'candidate_void' due to missing prerequisites. Pre-call inventory included 'base_worksheet' and 'store_expanded'; 'account_index' (required output) was absent. The operation voided the candidate, reducing work_units by 1 and remaining_calls from 6 to 5. No outputs were added or replaced; 'account_index' remained missing. The failure aligns with feedback indicating no completion of 'account_index', likely due to unmet dependencies despite available starting_stock. Hypothesis: 'account_index' requires 'dictionary_attached' or 'source_rows' which were missing in pre-call inventory.

## R03-004

The action 'load_dictionary' with work_order_id 'ledger-r03-training-14' resulted in candidate_void due to reapplication of an already attached dictionary. Immediate effects: 'candidate_voided' was set to true, 'remaining_calls' and 'work_units' each decreased by 1, and 'work_order_ended' was marked as true. The output 'dictionary_attached' remained present, but the operation failed because the dictionary was already attached, violating the single-use processing rule. Pre-call inventory included 'base_worksheet' and 'dictionary_attached'; post-call, 'available_outputs' remained unchanged. The failure was confirmed by feedback with process_score 0.25 and reward 0, indicating invalid reprocessing of an already completed operation.

## R03-005

The action 'map_lines' with work_order_id 'ledger-r03-training-15' resulted in 'candidate_void' due to missing prerequisites. Pre-call available_outputs included 'account_expanded', 'base_worksheet', 'dictionary_attached', 'store_expanded' (case R15) and 'account_expanded', 'base_worksheet', 'store_expanded' (case R16). The operation failed because required outputs like 'account_index', 'mapped_rows', and 'store_totals' were absent, leading to voided candidate status. Immediate effects: work_units dropped from 6→5, remaining_calls from 6→5, and 'candidate_voided' was marked true. The failure aligns with missing inputs (e.g., 'account_index' not in starting_stock for R16) and repeated operation attempts on voided candidates. Hypothesis: Missing 'account_index' and 'mapped_rows' directly caused the void, as these are critical for mapping lines to postings.

## R03-006

The expand_account tool was successfully applied to seven distinct work orders (R02, R03, R08, R10, R12, R18, R20) with work_order_id parameters, adding "account_expanded" to available_outputs in each case. Each call consumed 1 remaining_call and 1 work_unit, resulting in processing_completed status across all instances. The action directly materialized "account_expanded" as a required output for account-handoff tasks, confirming its presence in available_outputs after each execution. The immediate effect was consistent addition of "account_expanded" without failure, aligning with the required_output for account-related workflows.

## R03-007

The action 'index_accounts' was executed for work_order_id 'ledger-r03-training-04', adding 'account_index' to available_outputs and consuming 1 work unit and 1 remaining call. This operation succeeded with 'processing_completed' status, confirming 'account_index' as a new output. The immediate effect aligns with the required output for the task, with no failures or resource depletion noted in the pre-call inventory.

## R03-008

The load_dictionary action was executed four times (cases R06, R09, R11, R16) with the same work_order_id, adding 'dictionary_attached' to available_outputs in each instance. Each call reduced remaining_calls by 1 and work_units by 1, resulting in processing_completed status. The dictionary attachment was confirmed in all cases, with no failures, and no outputs removed. The action's immediate effect was the addition of 'dictionary_attached', which is a required prerequisite for subsequent mapping_lines and aggregate operations. The recorded resource cost was 1 call and 1 work unit per execution, with no evidence of missing prerequisites or voided candidates.

## R03-009

The action 'expand_period' was executed for multiple work orders (R03, R05, R08, R09, R10, R12, R16, R19, R20) with the argument 'work_order_id' set to specific ledger IDs. Each call added 'period_expanded' and 'source_rows' to available_outputs, reduced remaining_calls by 1, and consumed 1 work unit. The immediate effect was successful processing (processing_completed) for all cases, but publication acceptance varied (accepted for R03/R05/R08/R09/R10, rejected for R19). The hypothesis is that the presence of 'period_expanded' and 'source_rows' in available_outputs, combined with sufficient work units (pre-call count ≥7), predicts successful processing, though publication acceptance depends on meeting the specific deliverable requirements (e.g., 'period_expanded' for R03 vs 'source_rows' for R08). Missing prerequisites (e.g., 'dictionary_attached' in R09) or resource depletion (work_units <1) could cause publication rejection.

## R03-010

The action 'expand_store' was applied to seven work orders (R01-R03, R08, R13-R18) with work_order_ids 'ledger-r03-training-01' to 'ledger-r03-training-18'. Each call added 'store_expanded' to available_outputs, reduced remaining_calls by 1 and work_units by 1, and marked the operation as 'processing_completed'. The required_output 'store_expanded' was confirmed in all cases, though one (R18) failed publication due to mismatched requirements. Prerequisites were met via the base_worksheet, and no missing inputs were recorded. The immediate effect included 7 instances of 'store_expanded' added, 7 decrements to remaining_calls, and 7 decrements to work_units.

## R03-011

The action 'map_lines' was applied to five work orders (R05, R06, R07, R10, R20) with the work_order_id argument. Each call removed 'source_rows' from available_outputs and added 'mapped_rows', reducing remaining_calls and work_units by 1. Four submissions (R05, R06, R07, R10) were accepted, while R20's submission was rejected. The immediate effect confirmed 'mapped_rows' as the output, with 'source_rows' absent post-processing. Pre-call inventory included 'source_rows' in all cases, and 'mapped_rows' was added as the product. The hypothesis is that 'source_rows' presence is a prerequisite for 'map_lines' success, but 'mapped_rows' addition is the direct effect, with publication acceptance dependent on target alignment.
