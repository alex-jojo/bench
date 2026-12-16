# L1 Skill Library

## R03-001

The action 'expand_account' was executed with work_order_id 'ledger-r03-training-11', resulting in an immediate effect of 'candidate_void'. This voided the candidate, ended the work order, and consumed 1 work unit and 1 remaining call. The available_outputs before the call were ['account_index', 'base_worksheet', 'dictionary_attached'], which were removed post-action. The operation failed due to repeated processing of 'expand_account', which was already completed in the initial state, violating the single-use constraint. The prerequisite 'account_expanded' was absent, and the action's product could not be applied without it, leading to irreversible failure.

## R03-002

The action 'expand_period' was executed with work_order_id 'ledger-r03-training-13', resulting in a 'candidate_void' status. This voided the operation due to a failed prerequisite, reducing remaining_calls and work_units by 1 each. Pre-call available_outputs were ['base_worksheet', 'dictionary_attached', 'store_expanded'], and the voided state removed 'period_expanded' from potential outputs. The operation's failure is confirmed by irreversible_failure: true and process_score: 0.25, indicating partial progress but no valid output creation.

## R03-003

The action 'index_accounts' with work_order_id 'ledger-r03-training-12' resulted in a 'candidate_void' status. This failed processing removed 'base_worksheet' and 'store_expanded' from available_outputs, replaced them with 'account_expanded', and consumed 1 call and 1 work unit. The operation's irreversible failure stemmed from missing prerequisites (e.g., 'source_rows' not present), as evidenced by the pre-call inventory lacking required inputs for the index_accounts tool. The hypothesis is that the absence of 'source_rows' and other missing outputs directly caused the candidate_void outcome, as these were critical for the operation's success.

## R03-004

load_dictionary was attempted with work_order_id ledger-r03-training-14, resulting in candidate_void status. This voided the only candidate, ending the order with remaining_calls=5, work_units=5, and work_order_ended=true. The operation failed without completing prerequisites, preserving pre-call inventory ['base_worksheet','dictionary_attached','store_expanded'] and recording irreversible_failure=true. No outputs were added or replaced, maintaining available_outputs unchanged.

## R03-005

The action 'map_lines' was executed with work_order_id 'ledger-r03-training-15' and 'ledger-r03-training-16', resulting in a 'candidate_void' status. Pre-call inventory included outputs like 'account_expanded', 'base_worksheet', and 'store_expanded', but missing prerequisites such as 'account_index' and 'dictionary_attached' led to failure. The immediate effect removed 'mapped_rows' and 'source_rows' from available_outputs, reduced work_units and remaining_calls, and marked the work_order_ended. The hypothesis is that the absence of required inputs ('account_index', 'dictionary_attached') and repeated operations caused the void status, preventing the production of 'store_totals'.

## R03-006

The action 'expand_account' was executed with work_order_id 'ledger-r03-training-02', adding 'account_expanded' to available_outputs while consuming 1 call and 1 work unit. This operation succeeded (processing_completed) and replaced the pre-call state's missing 'account_expanded' output, reducing remaining_calls from 7 to 6 and work_units from 6 to 5. The prerequisite 'base_worksheet' and 'dictionary_attached' were confirmed present in starting_stock, validating the operation's legality. No prior 'account_expanded' existed in available_outputs before this call.

## R03-007

The action 'index_accounts' was executed with work_order_id 'ledger-r03-training-04', producing 'account_index' and consuming 1 work unit. The operation succeeded (processing_completed), adding 'account_index' to available_outputs while reducing remaining_calls by 1 and work_units by 1. This aligns with the observed state_diff and feedback from case R04, where the index was successfully created without prerequisite failures or resource depletion. The only uncertainty remains about the single instance where 'processing_completed' prediction was null, but no counterexamples exist to contradict the general pattern of success when prerequisites are met. Prerequisites 'dictionary_attached' and 'base_worksheet' must be present for the action to complete successfully, as shown in consistent examples.

## R03-008

The action 'load_dictionary' with argument bindings {"work_order_id": "ledger-r03-training-06"} resulted in processing_completed when 'dictionary_attached' was not already present in available_outputs. It added 'dictionary_attached' to available_outputs, reduced remaining_calls by 1, and decreased work_units by 1. However, a counterexample showed the same action resulted in 'candidate_void' when 'dictionary_attached' was added but other prerequisites were unmet. The revised rule requires 'dictionary_attached' to be absent before the action and no conflicting inventory changes to ensure processing_completed. Uncertainty remains about other unobserved dependencies affecting the outcome. The exact status names are 'processing_completed' and 'candidate_void'.

## R03-009

The action 'expand_period' reliably generates 'period_expanded' and 'source_rows' when invoked with a valid work_order_id and when 'account_expanded' and 'store_expanded' are present in available_outputs. This is evidenced by 9 consistent cases showing 'processing_completed' with these outputs added, while one counterexample failed due to missing preconditions ('candidate_void'). The hypothesis remains that 'expand_period' requires these two expanded groups to be available before execution, as their absence correlates with failure in the single contradicting case. Uncertainty persists about other potential dependencies not observed in the provided examples.

## R03-010

The action 'expand_store' was executed with work_order_id 'ledger-r03-training-01', resulting in the addition of 'store_expanded' to available_outputs. This consumed 1 remaining_call and 1 work_unit, leaving 7 work_units and 8 remaining_calls. The operation status is processing_completed, indicating successful execution without irreversible failure.

## R03-011

map_lines was executed with work_order_id 'ledger-r03-training-05', replacing 'source_rows' with 'mapped_rows' in available_outputs. This action consumed 1 call and 1 work unit, resulting in processing_completed status. The operation successfully transformed the worksheet by removing the original source rows and adding mapped rows with reporting lines assigned, fulfilling the required output for the 'Reporting-line detail' task.
