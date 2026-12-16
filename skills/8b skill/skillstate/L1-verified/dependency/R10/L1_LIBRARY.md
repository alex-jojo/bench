# L1 Skill Library

## R10-001

expand_account with work_order_id ledger-r10-training-13 resulted in candidate_void

## R10-002

The action 'expand_period' was executed with work_order_id 'ledger-r10-training-11', resulting in an immediate effect of 'candidate_void'. This status indicates the operation was voided, likely due to a repeated action or missing prerequisite. The state transitioned to 'work_order_ended' with work_units reduced to 4 and remaining_calls to 5. The required output 'period_expanded' was absent from available_outputs before the call, which may have triggered the void status. No new outputs were added, and the operation failed to materialize the period key as required.

## R10-003

index_accounts with work_order_id ledger-r10-training-12 failed as candidate_void due to repeated operation. The action's prerequisite outputs (base_worksheet, store_expanded) were available, but the index_accounts tool was already applied by the supplier, voiding the candidate. Immediate effect: work_order_ended=true, candidate_voided=true, work_units=4, remaining_calls=5, and account_index output was removed from available_outputs. The operation_status remains candidate_void with irreversible_failure=true. This confirms that applying index_accounts after supplier application voids the candidate regardless of prerequisites. Pre-call condition: check if index_accounts was already applied by the supplier. If yes, candidate_void occurs. Uncertainty remains about other tools' repeated applications.

## R10-004

The action 'load_dictionary' with work_order_id 'ledger-r10-training-14' resulted in a 'candidate_void' status. This voided the candidate, ended the work order, and consumed 1 work unit and 1 remaining call. The available outputs remained ['base_worksheet', 'dictionary_attached', 'store_expanded'], but the candidate_voided flag was set to true, indicating the operation failed to meet prerequisites or was redundantly applied. The operation_status is 'candidate_void', and the required_output 'source_rows' remains unfulfilled.

## R10-005

map_lines applied to work_order_id ledger-r10-training-15 and ledger-r10-training-16 resulted in candidate_void status. The action consumed 1 work unit and 1 remaining call, marking the operation as irreversible failure. Both cases show identical state transitions: work_order_ended and candidate_voided flags set to true, with available_outputs unchanged. The operation failed due to missing prerequisites (confirmed by process_score 0.2 and 0.333), but no specific output was voided. The required_output 'store_totals' remains unfulfilled.

## R10-006

The action 'expand_account' requires both 'period_expanded' and 'store_expanded' to be present in available_outputs to execute successfully. If either is missing, the action fails with 'candidate_void' status. This is confirmed by the counterexample where 'period_expanded' was absent, leading to failure, while other instances with both groups present succeeded with 'processing_completed'. The prerequisite is necessary and sufficient for the action's success, with no other hidden dependencies observed. Uncertainty remains about alternative scenarios with different missing outputs, but the current rule aligns with all consistent examples.

## R10-007

The action 'index_accounts' with argument binding 'work_order_id': 'ledger-r10-training-04' produced 'processing_completed' status when 'base_worksheet' and 'dictionary_attached' (starting_stock) were present, with correct tool order ('index_accounts' in listed_tool_order). This succeeded due to pre-call inventory containing these prerequisites, remaining work_units (7 → 6), and no failure. The hypothesis is that 'base_worksheet' and 'dictionary_attached' are necessary prerequisites, as evidenced by delta in remaining_calls (-1) and work_units (-1). However, a counterexample shows 'candidate_void' when 'dictionary_attached' was missing from starting_stock, proving its necessity. The operation's effect is confirmed by added 'account_index' and unchanged candidate_voided status. The revised rule requires 'base_worksheet' and 'dictionary_attached' as essential prerequisites, with correct tool order, to predict success.

## R10-008

The action 'load_dictionary' successfully attaches the account dictionary, adding 'dictionary_attached' to available_outputs. It consumes 1 work unit and completes processing without voiding candidates when 'dictionary_attached' is absent, work_order_id is current, and no prerequisites are missing. The status transitions to 'processing_completed' with no output removal. Uncertainty remains in isolated cases lacking cross-verification. The counterexample shows that calling 'load_dictionary' when 'dictionary_attached' is already present voids the candidate, confirming the necessity of its absence for successful processing.

## R10-009

The action 'expand_period' with work_order_id 'ledger-r10-training-02' was executed, adding 'period_expanded' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, resulting in processing_completed. The pre-call inventory included 'base_worksheet' and 'dictionary_attached', and the operation succeeded without prerequisites or resource depletion.

## R10-010

The action 'expand_store' requires the 'base_worksheet' from starting_stock and consumes 1 call/work unit, producing 'store_expanded' when executed with a valid work_order_id. This output enables subsequent processing steps. Predictions of 'processing_completed' align with successful execution, while null predictions indicate missing prerequisites or unobserved conditions. The rule holds consistently across examples with 'base_worksheet' availability, but uncertainty remains for cases where 'expand_store' is called without required inputs or with conflicting tool orders.

## R10-011

The action 'map_lines' with work_order_id 'ledger-r10-training-05' executed successfully, transitioning 'source_rows' to 'mapped_rows' in available_outputs, consuming 1 call and 1 work unit. This aligns with the required_output 'mapped_rows' for reporting-line detail, confirmed by processing_completed status and state_diff showing 'source_rows' removed and 'mapped_rows' added.
