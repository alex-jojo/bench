# L1 Skill Library

## R08-001

The action 'expand_account' was executed with work_order_id 'ledger-r08-training-11', resulting in a 'candidate_void' status due to a repeated operation. This voided the only candidate, ending the order with remaining_calls reduced by 1 and work_units depleted by 1. The available_outputs remained unchanged as ['account_index', 'base_worksheet', 'dictionary_attached'], and the operation's irreversible_failure flag was set to true.

## R08-002

The 'expand_store' action inconsistently produces 'store_expanded' despite marking 'candidate_void', contradicting its stated output. This occurs with 'processing_completed' status, indicating partial execution but output generation. The prerequisite 'store_expanded' is neither necessary nor sufficient, as it is generated independently. Exact status names are 'candidate_void' (failure) and 'processing_completed' (partial execution). Uncertainty remains about direct dependencies due to conflicting outcomes across examples.

## R08-003

The action 'index_accounts' can lead to 'candidate_void' if executed without required prerequisites (e.g., missing 'account_expanded' or repeated operation), but this is not guaranteed. The counterexample shows 'index_accounts' completed without voiding, indicating prerequisites may vary. The failure likely stems from missing dependencies, not the action itself. No definitive conditions are observable, leaving uncertainty about direct dependencies.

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

The action 'expand_period' requires the 'base_worksheet' and a valid work_order_id to produce 'period_expanded' without prior existence. It consumes 1 work_unit and 1 remaining_call, transitioning from 'base_worksheet' to 'period_expanded' with 'processing_completed' status. The tool's output matches its description, confirming successful group expansion. No prerequisites beyond the worksheet and work_order_id are needed, though one instance shows a null prediction against an expected completion, indicating potential ambiguity in edge cases.

## R08-010

The action 'expand_store' requires 'period_expanded' in available_outputs to succeed. If 'period_expanded' is missing, the action fails with 'candidate_void' status. The presence of 'period_expanded' is necessary for 'expand_store' to produce 'store_expanded' and reduce work_units/calls. This condition is supported by one consistent example and contradicted by one counterexample, leaving uncertainty about other potential prerequisites.

## R08-011

The action 'map_lines' was executed with work_order_id 'ledger-r08-training-05' (and similar IDs across cases), converting 'source_rows' to 'mapped_rows' by removing the former and adding the latter. This operation consumed 1 call and 1 work unit, marking it as 'processing_completed'. The immediate effect included replacing 'source_rows' with 'mapped_rows' in available_outputs, while preserving other outputs like 'account_expanded' and 'dictionary_attached'. Feedback showed mixed process scores (0.666–0.8) and rewards (0–1), but all cases confirmed successful processing without irreversible failure. The operation's success was validated by the presence of 'mapped_rows' in post-state outputs across all cases.
