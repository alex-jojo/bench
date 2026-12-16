# L1 Skill Library

## R05-001

expand_period with work_order_id ledger-r05-training-11 resulted in candidate_void status. Pre-call inventory included ['account_index', 'base_worksheet', 'dictionary_attached']. Immediate effect: operation_status 'candidate_void', remaining_calls -1, work_units -1, work_order_ended true. Hypothesis: The action failed due to missing prerequisites (e.g., unexpanded period group) despite available_outputs containing base_worksheet and indexes, as evidenced by the irreversible_failure flag and state_diff indicating output removal. However, cross_feedback contradicts this: expand_period successfully added 'period_expanded' output in multiple counterexamples, indicating prerequisites were met. The candidate_void status may stem from other missing prerequisites not related to the period group. Testable condition: expand_period requires 'base_worksheet', 'account_index', and 'dictionary_attached' to be present; absence of these causes candidate_void. Uncertainty remains about other potential prerequisites or resource limits.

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

The action 'index_accounts' requires 'account_index' to be absent from starting_stock to succeed. If 'account_index' is already present, the action voids the candidate. This is confirmed by one counterexample where 'account_index' was in starting_stock, leading to 'candidate_void', contradicting the initial claim of successful completion. The revised rule states that 'index_accounts' is only valid when 'account_index' is not pre-existing, making its creation the sole new output. Uncertainty remains about other potential dependencies not observed in the examples.

## R05-008

The action **load_dictionary** requires the prerequisite output `dictionary_attached` to be absent before execution. It consumes 1 work unit and reduces `remaining_calls` by 1, producing `dictionary_attached` in `available_outputs` with status `processing_completed` if prerequisites are met. The counterexample shows failure when `dictionary_attached` was already present, causing `candidate_void` status and unchanged `work_units`. Pre-call condition: `dictionary_attached` must be missing; status depends on successful output creation. Uncertainty remains about indirect dependencies not observed in examples.

## R05-009

The action 'expand_period' was executed with work_order_id 'ledger-r05-training-02', adding 'period_expanded' to available_outputs. This consumed 1 call and 1 work_unit, completing processing with status 'processing_completed'. The prerequisite 'period_expanded' was absent pre-call, and its addition aligns with the tool's documented output. The hypothesis is that the action succeeded due to the absence of 'period_expanded' in the pre-call inventory, as evidenced by the state_diff showing its addition and the feedback indicating no irreversible failure.

## R05-010

The action **expand_store** was executed with work_order_id **ledger-r05-training-03**, adding **source_rows** and **store_expanded** to available_outputs. This consumed 1 remaining call and 1 work unit, reducing them from 7 to 6 and 5 to 4 respectively. The operation completed successfully (**processing_completed**) without voiding the candidate or ending the work order. Outputs **source_rows** and **store_expanded** were newly introduced, while **account_expanded** and **base_worksheet** remained unchanged. The action fulfilled the requirement to materialize the store key on records for the 'Store handoff' target.

## R05-011

The 'map_lines' action requires 'source_rows', 'account_index', and 'dictionary_attached' to be present for successful execution. Failure occurs if any prerequisite is missing, resulting in 'candidate_void' status. Success produces 'mapped_rows' and consumes one call/work unit. The revised rule holds against counterexamples where missing prerequisites (source_rows, dictionary_attached) caused failure, while consistent cases showed expected processing completion. Uncertainty remains about other potential dependencies not observed in the data.
