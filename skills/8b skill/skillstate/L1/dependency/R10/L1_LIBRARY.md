# L1 Skill Library

## R10-001

expand_account with work_order_id ledger-r10-training-13 resulted in candidate_void

## R10-002

The action 'expand_period' was executed with work_order_id 'ledger-r10-training-11', resulting in an immediate effect of 'candidate_void'. This status indicates the operation was voided, likely due to a repeated action or missing prerequisite. The state transitioned to 'work_order_ended' with work_units reduced to 4 and remaining_calls to 5. The required output 'period_expanded' was absent from available_outputs before the call, which may have triggered the void status. No new outputs were added, and the operation failed to materialize the period key as required.

## R10-003

index_accounts with work_order_id ledger-r10-training-12 failed as candidate_void due to repeated operation. The action's prerequisite outputs (base_worksheet, store_expanded) were available, but the index_accounts tool was already applied by the supplier, voiding the candidate. Immediate effect: work_order_ended=true, candidate_voided=true, work_units=4, remaining_calls=5, and account_index output was removed from available_outputs. The operation_status remains candidate_void with irreversible_failure=true.

## R10-004

The action 'load_dictionary' with work_order_id 'ledger-r10-training-14' resulted in a 'candidate_void' status. This voided the candidate, ended the work order, and consumed 1 work unit and 1 remaining call. The available outputs remained ['base_worksheet', 'dictionary_attached', 'store_expanded'], but the candidate_voided flag was set to true, indicating the operation failed to meet prerequisites or was redundantly applied. The operation_status is 'candidate_void', and the required_output 'source_rows' remains unfulfilled.

## R10-005

map_lines applied to work_order_id ledger-r10-training-15 and ledger-r10-training-16 resulted in candidate_void status. The action consumed 1 work unit and 1 remaining call, marking the operation as irreversible failure. Both cases show identical state transitions: work_order_ended and candidate_voided flags set to true, with available_outputs unchanged. The operation failed due to missing prerequisites (confirmed by process_score 0.2 and 0.333), but no specific output was voided. The required_output 'store_totals' remains unfulfilled.

## R10-006

The action 'expand_account' was executed with work_order_id 'ledger-r10-training-03', adding 'account_expanded' and 'source_rows' to available_outputs. This consumed 1 remaining_call and 1 work_unit, transitioning the state from pre-call inventory ['base_worksheet', 'period_expanded', 'store_expanded'] to post-call inventory ['account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'], with operation_status 'processing_completed'.

## R10-007

The action 'index_accounts' with argument binding 'work_order_id': 'ledger-r10-training-04' produced 'processing_completed' status, adding 'account_index' to available_outputs. This succeeded due to pre-call inventory containing 'base_worksheet' and 'dictionary_attached' (starting_stock), and remaining work_units (7 → 6). The hypothesis is that the presence of these prerequisites and correct tool order ('index_accounts' in listed_tool_order) predicts success, as evidenced by the delta in remaining_calls (-1) and work_units (-1), with no recorded failure. The operation's effect is confirmed by the added 'account_index' and unchanged candidate_voided status.

## R10-008

The action 'load_dictionary' was executed with work_order_id 'ledger-r10-training-06', adding 'dictionary_attached' to available_outputs. It consumed 1 work unit and 1 remaining call, resulting in processing_completed. The output 'dictionary_attached' was newly added, while no outputs were removed. This action was successfully applied across multiple cases (R06, R09, R11, R16) without voiding candidates or failing irreversibly.

## R10-009

The action 'expand_period' with work_order_id 'ledger-r10-training-02' was executed, adding 'period_expanded' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, resulting in processing_completed. The pre-call inventory included 'base_worksheet' and 'dictionary_attached', and the operation succeeded without prerequisites or resource depletion.

## R10-010

The action 'expand_store' was executed with work_order_id 'ledger-r10-training-01', adding 'store_expanded' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 8 to 7 and work_units from 7 to 6. The prerequisite 'base_worksheet' from starting_stock was confirmed, and no failures occurred. The output 'store_expanded' became available, enabling subsequent processing steps for the required deliverable.

## R10-011

The action 'map_lines' with work_order_id 'ledger-r10-training-05' executed successfully, transitioning 'source_rows' to 'mapped_rows' in available_outputs, consuming 1 call and 1 work unit. This aligns with the required_output 'mapped_rows' for reporting-line detail, confirmed by processing_completed status and state_diff showing 'source_rows' removed and 'mapped_rows' added.
