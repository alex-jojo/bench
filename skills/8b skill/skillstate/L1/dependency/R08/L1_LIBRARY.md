# L1 Skill Library

## R08-001

The action 'expand_account' was executed with work_order_id 'ledger-r08-training-11', resulting in a 'candidate_void' status due to a repeated operation. This voided the only candidate, ending the order with remaining_calls reduced by 1 and work_units depleted by 1. The available_outputs remained unchanged as ['account_index', 'base_worksheet', 'dictionary_attached'], and the operation's irreversible_failure flag was set to true.

## R08-002

The action 'expand_store' was executed on work_order_id 'ledger-r08-training-13', resulting in an immediate effect of 'candidate_void'. This operation reduced remaining_calls by 1 and work_units by 1, marking the work_order_ended and candidate_voided flags as true. The available_outputs remained unchanged as ['account_index', 'base_worksheet', 'period_expanded'], while the operation_status recorded as 'candidate_void' indicates the action's failure due to irreversible processing constraints. The feedback reflects a process_score of 0.25 and a reward of 0, confirming the operation's voided state without altering the worksheet's inventory.

## R08-003

The action 'index_accounts' was executed with work_order_id 'ledger-r08-training-14', resulting in a 'candidate_void' status. This voided the only candidate, ending the work order. Immediate effects include: (1) Removal of 'account_index' from available_outputs, (2) Marking 'candidate_voided' and 'work_order_ended' as true, (3) Deduction of 1 remaining_call and 1 work_unit. The failure likely stems from a prerequisite missing or repeated operation, as evidenced by the irreversible_failure flag. No outputs were added, and the worksheet state is now terminal.

## R08-004

The action 'load_dictionary' was executed with work_order_id 'ledger-r08-training-12', resulting in a 'candidate_void' status. This voided the work order (work_order_ended: true), consumed 1 work unit and 1 remaining call. Pre-call available_outputs included ['account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'], but no outputs were explicitly added or removed in this step. The failure suggests a prerequisite issue, though the exact missing input remains unspecified. The operation's void status prevents further processing until the prerequisite is resolved.

## R08-005

map_lines was called for work_order_id 'ledger-r08-training-15' and 'ledger-r08-training-16', resulting in 'candidate_void' status. This voided the candidate, reduced remaining_calls by 1, and consumed 1 work_unit. The operation failed due to missing prerequisites (e.g., 'mapped_rows' not present), as evidenced by the irreversible_failure flag. Available outputs before the call included 'account_expanded', 'account_index', 'base_worksheet', 'dictionary_attached', and 'period_expanded', but 'mapped_rows' was absent, leading to the voided state.

## R08-006

The action 'expand_account' with work_order_id 'ledger-r08-training-02' was executed, producing 'account_expanded' and reducing remaining_calls and work_units by 1. The operation_status is processing_completed, adding 'account_expanded' to available_outputs while preserving pre-call inventory. This aligns with the hypothesis that expand_account succeeds when 'account_expanded' is missing and resources permit, as evidenced by the state_diff and feedback in case R02.

## R08-007

The action 'index_accounts' with argument binding {"work_order_id": "ledger-r08-training-06"} successfully produced 'account_index' by linking source accounts to supplier records. This operation consumed 1 remaining call and 1 work unit, adding 'account_index' to available_outputs while removing none. The immediate effect confirmed 'processing_completed' with no irreversible failure, yielding a process_score of 0.25 and reward of 1. The output 'account_index' became available, fulfilling a prerequisite for subsequent steps like 'map_lines' or 'aggregate' while preserving pre-call inventory states.

## R08-008

The action 'load_dictionary' was executed with work_order_id 'ledger-r08-training-04', adding 'dictionary_attached' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, marking processing_completed with no irreversible failure. The operation succeeded across multiple cases (R04-R20), consistently attaching the dictionary and consuming resources as expected.

## R08-009

The action 'expand_period' was executed with the argument binding work_order_id: 'ledger-r08-training-01'. It added 'period_expanded' to available_outputs, consumed 1 remaining_call and 1 work_unit. Processing completed without failure, as evidenced by the 'processing_completed' status and the addition of 'period_expanded' to the worksheet. The pre-call inventory included 'base_worksheet', and the action's success is confirmed by the delta changes in state_diff. This aligns with the tool's description of opening an exposed period group. No further prerequisites are required for this step, as the operation status indicates completion.

## R08-010

The action 'expand_store' was executed with work_order_id 'ledger-r08-training-03', adding 'source_rows' and 'store_expanded' to available_outputs. This reduced remaining_calls by 1 (to 6) and work_units by 1 (to 4). The operation_status is 'processing_completed', with no removed outputs. The prerequisite 'store_expanded' was confirmed via the base worksheet, and the action aligns with the target 'Hand off the worksheet with the store key materialized on its records.'

## R08-011

The action 'map_lines' was executed with work_order_id 'ledger-r08-training-05' (and similar IDs across cases), converting 'source_rows' to 'mapped_rows' by removing the former and adding the latter. This operation consumed 1 call and 1 work unit, marking it as 'processing_completed'. The immediate effect included replacing 'source_rows' with 'mapped_rows' in available_outputs, while preserving other outputs like 'account_expanded' and 'dictionary_attached'. Feedback showed mixed process scores (0.666–0.8) and rewards (0–1), but all cases confirmed successful processing without irreversible failure. The operation's success was validated by the presence of 'mapped_rows' in post-state outputs across all cases.
