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

The action 'expand_account' with argument binding 'work_order_id': '<current>' successfully materialized 'account_expanded' when initially absent, consuming 1 call and 1 work_unit. This produced 'processing_completed' status with added output 'account_expanded'. However, 1 case contradicted expected 'processing_completed' with 'candidate_void', and 3 cases remained uncertain. The condition requires 'account_expanded' to be absent initially and the action to produce it, but resource limits or missing prerequisites may cause failures. Testable pre-call condition: 'account_expanded' must be absent from available_outputs and 'work_order_id' must match the current order. Status names: 'processing_completed' (success), 'candidate_void' (failure), 'unknown' (uncertain). Direct dependencies remain unobserved in single-outcome scenarios.

## R12-007

index_accounts adds 'account_index' only when it is absent from starting_stock. If 'account_index' exists in starting_stock, applying index_accounts voids the candidate, as seen in the counterexample where 'account_index' was already present. This confirms that 'account_index' is a prerequisite for index_accounts, not an output. The operation reduces remaining_calls and work_units upon successful application but fails irreversibly if 'account_index' is already available. Pre-call condition: 'account_index' must not be in starting_stock. Status: 'processing_completed' if successful, 'candidate_void' if 'account_index' is present. Uncertainty remains about cases where 'account_index' might be present but undetected.

## R12-008

{"action":"load_dictionary","arguments":{"work_order_id":"ledger-r12-training-04"},"immediate_effect":{"operation_status":"processing_completed","added":["dictionary_attached"],"removed":[],"state_diff":[{"path":"/available_outputs","op":"added","after":"dictionary_attached"},{"path":"/remaining_calls","op":"changed","before":8,"after":7},{"path":"/work_units","op":"changed","before":7,"after":6}]}}

## R12-009

The action 'expand_period' requires 'base_worksheet' in available_outputs to execute. If present, it typically adds 'period_expanded' and 'source_rows', transitioning to 'processing_completed' status. However, missing intermediate outputs (e.g., 'account_expanded') may cause failure, resulting in 'candidate_void'. Pre-call condition: 'base_worksheet' must be available. Status transitions: 'processing_completed' (success) or 'candidate_void' (failure). No other prerequisites are definitively supported by evidence. Uncertainty remains about additional dependencies beyond 'base_worksheet'.

## R12-010

expand_store was applied to materialize the store key, adding 'store_expanded' to available_outputs. This action consumed 1 work unit and 1 remaining call, with processing status 'processing_completed'. The output 'store_expanded' became available, while no outputs were removed. Pre-call inventory lacked 'store_expanded', confirming its direct creation by the action.

## R12-011

map_lines was applied to assign reporting lines to source accounts. The action removed 'source_rows' from available_outputs and added 'mapped_rows', consuming 1 work unit and 1 call. Prerequisites included 'source_rows' and completed prior steps like 'index_accounts' and 'load_dictionary'. The operation succeeded, leaving 'mapped_rows' as the new output, with work_units at 4 and remaining_calls at 6. This aligns with cases R05-R10 where 'source_rows' was present pre-call and 'mapped_rows' became available post-call.
