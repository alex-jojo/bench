# L1 Skill Library

## R05-001

expand_period with work_order_id ledger-r05-training-11 resulted in candidate_void status. Pre-call inventory included ['account_index', 'base_worksheet', 'dictionary_attached']. Immediate effect: operation_status 'candidate_void', remaining_calls -1, work_units -1, work_order_ended true. Hypothesis: The action failed due to missing prerequisites (e.g., unexpanded period group) despite available_outputs containing base_worksheet and indexes, as evidenced by the irreversible_failure flag and state_diff indicating output removal.

## R05-002

The action 'expand_store' with work_order_id 'ledger-r05-training-13' resulted in 'candidate_void' status. It consumed 1 work unit and 1 remaining call, but failed to produce 'store_expanded' as required. The pre-call available_outputs lacked 'store_expanded', and the operation's irreversible_failure flag was true. This voided the candidate, ending the work order without completing the required deliverable.

## R05-003

The action 'index_accounts' was executed with work_order_id 'ledger-r05-training-14', resulting in a 'candidate_void' status. This voided the operation's candidate, reducing remaining_calls by 1 and work_units by 1, while maintaining available_outputs as ['account_expanded', 'account_index', 'base_worksheet']. The failure indicates a prerequisite issue or repeated operation, as evidenced by the irreversible_failure flag and zero reward.

## R05-004

The action 'load_dictionary' was executed with work_order_id 'ledger-r05-training-12'. The immediate effect resulted in 'candidate_void' status due to missing prerequisite 'dictionary_attached'. Available outputs were reduced to ['account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'], and 'dictionary_attached' was added then removed. Resource costs: 1 remaining call (-1), 1 work unit (-1). The operation failed as 'dictionary_attached' was not present before the call, violating the prerequisite requirement.

## R05-005

The action 'map_lines' was attempted on work_order_id 'ledger-r05-training-15' and 'ledger-r05-training-16', both resulting in 'candidate_void' status. The immediate effect included decrementing remaining_calls by 1 and work_units by 1, with 'candidate_voided' set to true. Pre-call available_outputs for R15 included ['account_expanded','account_index','base_worksheet','dictionary_attached','period_expanded'], missing 'mapped_rows' required for 'map_lines'. For R16, available_outputs were ['account_expanded','account_index','base_worksheet','period_expanded','source_rows','store_expanded'], also missing 'mapped_rows'. The failure stemmed from missing prerequisites, not resource depletion or repeated operations.

## R05-006

The action 'expand_account' was executed with work_order_id 'ledger-r05-training-01', adding 'account_expanded' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, resulting in 'processing_completed' status. The operation successfully materialized the original source account codes on the worksheet, fulfilling the target for account handoff. No prerequisites were missing, and the output replaced the previously missing 'account_expanded' in the inventory.

## R05-007

The action 'index_accounts' was executed with work_order_id 'ledger-r05-training-06', adding 'account_index' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 9 to 8 and work_units from 7 to 6. The operation completed successfully (processing_completed) without voiding the candidate, preserving prior outputs like 'base_worksheet', 'account_expanded', and 'store_expanded'. The prerequisite 'account_index' was not pre-existing in available_outputs before the call, confirming its creation as the sole new output.

## R05-008

The action **load_dictionary** was executed with the argument `work_order_id: ledger-r05-training-04`, successfully adding the output `dictionary_attached` to `available_outputs`. This consumed 1 work unit and reduced remaining calls by 1, aligning with the pre-call inventory of `work_units:7` and `remaining_calls:8`. The operation status was `processing_completed`, and no prerequisites were missing, as `dictionary_attached` was not present before the call.

## R05-009

The action 'expand_period' was executed with work_order_id 'ledger-r05-training-02', adding 'period_expanded' to available_outputs. This consumed 1 call and 1 work_unit, completing processing with status 'processing_completed'. The prerequisite 'period_expanded' was absent pre-call, and its addition aligns with the tool's documented output. The hypothesis is that the action succeeded due to the absence of 'period_expanded' in the pre-call inventory, as evidenced by the state_diff showing its addition and the feedback indicating no irreversible failure.

## R05-010

The action **expand_store** was executed with work_order_id **ledger-r05-training-03**, adding **source_rows** and **store_expanded** to available_outputs. This consumed 1 remaining call and 1 work unit, reducing them from 7 to 6 and 5 to 4 respectively. The operation completed successfully (**processing_completed**) without voiding the candidate or ending the work order. Outputs **source_rows** and **store_expanded** were newly introduced, while **account_expanded** and **base_worksheet** remained unchanged. The action fulfilled the requirement to materialize the store key on records for the 'Store handoff' target.

## R05-011

The 'map_lines' action successfully transforms 'source_rows' into 'mapped_rows' by assigning reporting lines, consuming one call and work unit. It relies on pre-existing 'account_index' and 'dictionary_attached' for mapping, with success contingent on 'source_rows' availability. Failure in case R20 suggests missing prerequisites, while other cases show consistent processing completion and publication acceptance.
