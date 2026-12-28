# L1 Skill Library

## R09-001

The 'expand_account' action was attempted on work_order_id 'ledger-r09-training-13', but resulted in 'candidate_void' due to missing prerequisites. The operation permanently voided the candidate, ending the work_order with reduced work_units (6→5) and remaining_calls (6→5). Available outputs remained unchanged: ['account_index', 'base_worksheet', 'store_expanded']. The required output 'account_expanded' was not present in pre-call inventory, and the voided status confirms the operation's failure. A testable hypothesis: the absence of 'account_expanded' in starting_stock (initially_missing_outputs) directly caused the void, though evidence does not confirm this definitively.

## R09-002

The action 'expand_period' was called with work_order_id 'ledger-r09-training-11', but resulted in 'candidate_void' due to missing prerequisites. This voided the only candidate, ending the work order. Resources: work_units (5→4), remaining_calls (6→5). Available_outputs now include 'account_index', 'base_worksheet', and 'dictionary_attached', while 'period_expanded' remains missing. The failure confirms the required output 'period_expanded' was unattainable with the pre-call inventory, as no processing tool could materialize the period key. Immediate effect: work_order_ended=true, candidate_voided=true, and no outputs replaced. The void status indicates the action could not complete due to missing inputs, not a resource depletion or repeated operation.

## R09-003

The action 'index_accounts' was called with work_order_id 'ledger-r09-training-14', resulting in 'candidate_void' status. Pre-call available_outputs included 'account_index', 'base_worksheet', and 'store_expanded'. The operation failed due to prior supplier processing, voiding the candidate and ending the work_order (work_units: 5, remaining_calls: 5). Feedback indicated a process_score of 0.25 and task failure, with 'source_rows' as the required_output. The immediate effect removed 'account_index' from available_outputs and marked the work_order as ended. Hypothesis: Pre-call inventory of 'account_index' and 'base_worksheet' predicted the voided candidate status due to prior supplier processing.

## R09-004

The action 'load_dictionary' with work_order_id 'ledger-r09-training-12' failed as 'candidate_void', reducing work_units from 5 to 4 and remaining_calls from 6 to 5. Pre-call inventory included 'base_worksheet' and 'store_expanded', but 'dictionary_attached' was missing, causing the operation to void. The immediate effect removed 'dictionary_attached' from available_outputs and marked the work_order as ended. The failure stems from a missing prerequisite ('dictionary_attached') despite the correct work_order_id, with no subsequent submission attempts. Hypothesis: The absence of 'dictionary_attached' in pre-call inventory (confirmed via 'initially_missing_outputs') directly caused the candidate_void status, as the tool's prerequisite was unmet.

## R09-005

The action 'map_lines' with work_order_id 'ledger-r09-training-15' and 'ledger-r09-training-16' failed as 'candidate_void' due to missing prerequisites. Immediate effect: 'mapped_rows' and 'source_rows' were absent from available_outputs before the call, leading to voided candidate and resource depletion (work_units -1, remaining_calls -1). Outputs 'account_expanded', 'dictionary_attached', and 'store_totals' were missing in pre-call inventories, confirming indirect dependencies. Hypothesis: 'source_rows' and 'mapped_rows' are required for 'map_lines' to succeed, as their absence directly caused the failure. Testable: Verify 'source_rows' availability in starting_stock for R15/R16.

## R09-006

The `expand_account` action added `account_expanded` and `source_rows` to available_outputs, consuming 1 call and 1 work unit. It succeeded in 6/9 cases (R03, R05, R08, R09, R10, R20) with publication acceptance, but failed in 3 cases (R19, R16, R20) due to missing dependencies like `dictionary_attached` or incomplete processing. The immediate effect included added outputs and resource depletion, with publication status varying by case.

## R09-007

The action 'index_accounts' was applied with work_order_id 'ledger-r09-training-06', adding 'account_index' to available_outputs. This operation consumed 1 remaining_call and 1 work_unit, resulting in 'processing_completed' status. The output 'account_index' was newly introduced, while 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', and 'store_expanded' remained present. No outputs were removed. The operation succeeded without failure, aligning with the required_output 'account_index' for the 'Account index handoff' target.

## R09-008

The action 'load_dictionary' was applied to all nine work orders, adding 'dictionary_attached' to available_outputs, reducing remaining_calls by 1, and consuming 1 work unit per call. All calls resulted in 'processing_completed' with no failures, confirming the dictionary attachment prerequisite was met across all cases. The immediate effect included adding 'dictionary_attached' to each worksheet's available outputs, with no overlapping or conflicting changes. The hypothesis is that the pre-call absence of 'dictionary_attached' in all cases (count:9) directly caused the successful addition after applying 'load_dictionary' with the correct work_order_id.

## R09-009

The action 'expand_period' was applied to seven distinct work orders (R02, R03, R08, R09, R10, R12, R18, R20), each with unique work_order_ids. The operation added 'period_expanded' to available_outputs in all cases, reducing remaining_calls by 1 and work_units by 1 per call. No failures occurred; all operations were 'processing_completed'. The immediate effect included 'period_expanded' as a new output in each case, with no removed outputs. Pre-call inventory confirmed 'period_expanded' was missing in all cases, and its addition was validated by the worksheet's state changes.

## R09-010

The action 'expand_store' was applied to seven distinct work orders (R01-R03, R08, R13-R18), each with unique work_order_ids, resulting in the addition of 'store_expanded' to available_outputs. Each call consumed 1 work unit and reduced remaining_calls by 1, with 'processing_completed' status. The pre-call inventory confirmed 'store_expanded' was missing in all cases, and its addition fulfilled the required_output for each work order's target. The immediate effect included 'store_expanded' in available_outputs for all seven cases, with no failures or resource depletion. A testable hypothesis: the consistent addition of 'store_expanded' across all seven work orders confirms the action's success in materializing the store key for each target.

## R09-011

The 'map_lines' action successfully replaced 'source_rows' with 'mapped_rows' across five work orders, consuming 1 call and 1 work unit each time. Four submissions were accepted (R05, R06, R10, R07), while R20 failed publication due to mismatched required output 'source_rows' vs. produced 'mapped_rows'. Resource states showed consistent removal of 'source_rows' and addition of 'mapped_rows' with no repeated operations or missing prerequisites, though R20's rejection highlights a critical dependency on output alignment with the target.
