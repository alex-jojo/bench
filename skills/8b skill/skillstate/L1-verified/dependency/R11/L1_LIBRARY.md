# L1 Skill Library

## R11-001

expand_period failed with candidate_void status due to missing prerequisites. The action attempted to open the period group but was voided, leaving available_outputs unchanged as ['account_expanded', 'base_worksheet', 'dictionary_attached']. Resource costs: remaining_calls=5, work_units=5. The required_output 'period_expanded' remains unproduced, preventing deliverable completion. Hypothesis: The failure stems from missing 'period_expanded' dependency or repeated operation on already processed data.

## R11-002

Recognizing the voided expand_store operation due to missing prerequisites.

## R11-003

The 'index_accounts' action's failure to produce 'account_index' despite successful execution in counterexamples indicates inconsistent state tracking. The 'candidate_void' status arose not from missing prerequisites like 'dictionary_attached' or 'account_expanded' (which were present in starting_stock) but from unresolved conflicts in inventory updates. Repeated calls to 'index_accounts' without confirming output persistence caused irreproducible failures, as evidenced by 'account_index' appearing in 'added' but not 'available_outputs'. The testable pre-call condition is verifying 'account_index' persistence post-execution to prevent void status, as prerequisite presence alone is insufficient to guarantee success. Uncertainty remains about exact failure triggers, but dependency presence was not the root cause.

## R11-004

load_dictionary was applied with work_order_id 'ledger-r11-training-14', resulting in a candidate_void status. The operation failed due to redundant processing (dictionary_attached already exists in available_outputs), reducing remaining_calls by 1 and work_units by 1. Immediate effect: 'candidate_voided' flag set, 'dictionary_attached' remains in available_outputs, and 'work_order_ended' becomes true. Hypothesis: Pre-call presence of 'dictionary_attached' caused the void status, as loading a duplicate tool produces no new output and voids the candidate.

## R11-005

map_lines requires account_index as a prerequisite. The operation failed due to missing account_index, not source_rows, despite source_rows being present. Testable condition: map_lines can only be applied if account_index is available. The candidate_void status indicates incomplete prerequisites, specifically missing account_index, which is necessary for mapping. Source_rows alone is insufficient; account_index is required to link accounts to supplier records. The feedback confirms this by showing map_lines failed despite source_rows being present, contradicting the hypothesis that source_rows alone was sufficient. The uncertain case lacks explicit claims, leaving account_index as the unobserved dependency. No other outputs were added or removed, reinforcing that the failure was due to missing prerequisites, not inventory changes.

## R11-006

The action 'expand_account' successfully generated 'account_expanded' in all consistent cases, fulfilling the 'Account handoff' target. Pre-call conditions required 'base_worksheet' and absence of 'account_expanded'. The operation reduced work_units and remaining_calls by 1, with no failures. Predictions of 'processing_completed' aligned with outcomes, while null predictions indicated uncertainty. No counterexamples or resource depletion were observed. The exact status 'processing_completed' was achieved, confirming 'account_expanded' as a completed output. Uncertainty remains about prerequisites in cases with missing inventory or tied explanations.

## R11-007

The action 'index_accounts' was executed with work_order_id 'ledger-r11-training-04' (and others), producing 'account_index' as output. This operation consumed 1 call and 1 work unit, adding 'account_index' to available_outputs while removing none. The immediate effect confirmed 'processing_completed' status, with no irreversible failure, across multiple cases (R04-R20). The output 'account_index' became available in all instances, fulfilling the required output for account index handoff, while resource counts and state diffs consistently reflected the operation's impact.

## R11-008

The action 'load_dictionary' with argument bindings {"work_order_id": "ledger-r11-training-06"} added 'dictionary_attached' to available_outputs, consumed 1 call and 1 work unit, and completed processing without failure. Pre-call inventory lacked 'dictionary_attached', which was newly introduced, while 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', and 'store_expanded' remained unchanged. The operation status is 'processing_completed', and no outputs were removed.

## R11-009

The action 'expand_period' was executed with the argument 'work_order_id' from the opening context. This operation successfully added 'period_expanded' and 'source_rows' to the available_outputs, marking it as 'processing_completed'. The action consumed 1 work unit and 1 remaining call, reducing the worksheet's resources accordingly. The outputs 'period_expanded' and 'source_rows' are now available for subsequent processing steps, fulfilling the prerequisite for deliverables requiring period and source data.

## R11-010

expand_store was executed on work_order_id 'ledger-r11-training-02', adding 'store_expanded' to available_outputs. This consumed 1 call and 1 work unit, with a process score of 0.666... and reward of 1. The action succeeded without prerequisites, as 'store_expanded' was not present pre-call. Immediate effect: 'store_expanded' added, no removals. Pre-call inventory: ['account_expanded', 'base_worksheet', 'dictionary_attached'].

## R11-011

The action 'map_lines' requires 'source_rows' to be present and 'dictionary_attached'/'account_expanded' to exist before execution. Its success depends on these inputs being valid and not already processed. If 'source_rows' is missing or prerequisites are unmet, the action fails (candidate_void), leaving 'source_rows' intact. 'mapped_rows' is only added when the action completes successfully. Pre-call conditions must verify 'source_rows' presence and prerequisite availability, but failure remains possible due to unobserved dependencies.
