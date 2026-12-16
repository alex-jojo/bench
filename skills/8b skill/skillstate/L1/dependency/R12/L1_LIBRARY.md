# L1 Skill Library

## R12-001

The action 'expand_period' was attempted on work_order_id 'ledger-r12-training-13', resulting in 'candidate_void' status. The pre-call inventory included 'account_expanded', 'account_index', and 'base_worksheet', which remained unchanged. The operation failed due to being a repeated action, with work_units and remaining_calls both reduced by 1. The recorded feedback shows a process score of 0.25 and zero reward, confirming the operation's irreversibility and voiding of the candidate.

## R12-002

The action 'expand_store' was executed with work_order_id 'ledger-r12-training-11', resulting in a 'candidate_void' status. This occurred because the operation was repeated, as 'store_expanded' was already present in available_outputs. The immediate effect includes: (1) 'candidate_voided' set to true, (2) 'remaining_calls' and 'work_units' decremented by 1, (3) 'work_order_ended' marked as true, and (4) no new outputs added. The prerequisite 'store_expanded' was already materialized, invalidating the operation's necessity.

## R12-003

index_accounts with work_order_id ledger-r12-training-14 resulted in candidate_void status. The action consumed 1 work unit and 1 remaining call, transitioning the state from active to voided. Available outputs remained ['account_expanded', 'account_index', 'base_worksheet'], but the operation failed to produce required outputs due to prerequisite failure. The process score of 0.25 indicates partial execution, but the irreversible_failure flag confirms the operation's invalidity. This voided state prevents further processing until the missing prerequisite (likely account_index or base_worksheet) is resolved.

## R12-004

The action 'load_dictionary' with work_order_id 'ledger-r12-training-12' resulted in a 'candidate_void' status, failing to produce the required 'dictionary_attached' output. The pre-call inventory lacked 'dictionary_attached' in available_outputs, and the operation consumed 1 work unit and 1 remaining call, leaving 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', and 'store_expanded' as available outputs. The failure suggests either a missing prerequisite or repeated processing, as the operation status indicates irreversible failure without completing the required output.

## R12-005

map_lines with work_order_id ledger-r12-training-15 failed as candidate_void due to missing prerequisites. The action consumed 1 work unit and 1 remaining call, setting candidate_voided=true. Available outputs post-action excluded mapped_rows, with dictionary_attached present but source_rows absent. This aligns with case R15's feedback showing irreversible_failure=true and process_score=0.2, indicating prerequisite gaps in the inventory.

## R12-006

The action 'expand_account' with argument binding 'work_order_id': 'ledger-r12-training-01' successfully materialized the 'account_expanded' output, adding it to available_outputs. This operation consumed 1 remaining_call and 1 work_unit, transitioning the state from ['base_worksheet'] to ['account_expanded', 'base_worksheet'] with processing_completed status. The prerequisite 'account_expanded' was confirmed absent initially, and the action's product directly fulfilled the required_output for the 'Account handoff' target.

## R12-007

index_accounts was applied to work_order_id 'ledger-r12-training-06', adding 'account_index' to available_outputs. This reduced remaining_calls by 1 (from 9 to 8) and work_units by 1 (from 7 to 6). The operation completed without irreversible failure, preserving pre-call inventory of ['base_worksheet', 'account_expanded', 'period_expanded', 'store_expanded', 'source_rows'] and newly added 'account_index'.

## R12-008

{"action":"load_dictionary","arguments":{"work_order_id":"ledger-r12-training-04"},"immediate_effect":{"operation_status":"processing_completed","added":["dictionary_attached"],"removed":[],"state_diff":[{"path":"/available_outputs","op":"added","after":"dictionary_attached"},{"path":"/remaining_calls","op":"changed","before":8,"after":7},{"path":"/work_units","op":"changed","before":7,"after":6}]}}

## R12-009

The action 'expand_period' was executed with work_order_id 'ledger-r12-training-03', adding 'period_expanded' and 'source_rows' to available_outputs. This operation consumed 1 call and 1 work unit, transitioning the state from 7 remaining calls/work units to 6/4. The processing status is 'processing_completed', and no errors were recorded. The outputs 'period_expanded' and 'source_rows' are now available, fulfilling prerequisites for subsequent steps like publication in related work orders.

## R12-010

expand_store was applied to materialize the store key, adding 'store_expanded' to available_outputs. This action consumed 1 work unit and 1 remaining call, with processing status 'processing_completed'. The output 'store_expanded' became available, while no outputs were removed. Pre-call inventory lacked 'store_expanded', confirming its direct creation by the action.

## R12-011

map_lines was applied to assign reporting lines to source accounts. The action removed 'source_rows' from available_outputs and added 'mapped_rows', consuming 1 work unit and 1 call. Prerequisites included 'source_rows' and completed prior steps like 'index_accounts' and 'load_dictionary'. The operation succeeded, leaving 'mapped_rows' as the new output, with work_units at 4 and remaining_calls at 6. This aligns with cases R05-R10 where 'source_rows' was present pre-call and 'mapped_rows' became available post-call.
