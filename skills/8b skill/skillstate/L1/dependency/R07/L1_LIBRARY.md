# L1 Skill Library

## R07-001

expand_account with work_order_id 'ledger-r07-training-11' resulted in candidate_void status. The available_outputs ['account_index', 'base_worksheet', 'dictionary_attached'] were removed, and no new outputs were added. Remaining calls decreased to 5, work_units to 4, and the work_order_ended flag was set to true. The operation failed due to repeated processing or missing prerequisites, as evidenced by the irreversible_failure flag.

## R07-002

expand_store with work_order_id ledger-r07-training-13 failed as candidate_void, voiding the operation and ending the work order with remaining_calls=5 and work_units=5. The available_outputs remained ['base_worksheet', 'dictionary_attached', 'period_expanded'] but the candidate_voided flag was set to true, indicating irreversible failure with no effect on the worksheet.

## R07-003

The action 'index_accounts' with argument binding {"work_order_id": "ledger-r07-training-12"} resulted in a 'candidate_void' status. This occurred because the operation was already performed by the supplier or during this order, permanently voiding the only candidate. The immediate effect included removing 'account_index' from available_outputs, reducing 'remaining_calls' by 1, and decreasing 'work_units' by 1. The work_order_ended flag was set to true, and the operation_status became 'candidate_void' with irreversible_failure: true. No new outputs were added, and the required_output 'account_index' was already present before the call, triggering the void.

## R07-004

load_dictionary was attempted with work_order_id ledger-r07-training-14, resulting in candidate_void status. The operation removed dictionary_attached from available_outputs, consumed 1 work_unit and 1 remaining_call, and marked the work_order as ended. The immediate_effect shows operation_status: candidate_void, with state changes to work_order_ended: true, candidate_voided: true, work_units: 5, remaining_calls: 5, and available_outputs missing dictionary_attached. This failure preserves pre-call inventory and records the voided candidate status without completing required outputs.

## R07-005

map_lines was attempted on work_order_id 'ledger-r07-training-15' and 'ledger-r07-training-16', resulting in 'candidate_void' status. This voided the candidate due to missing prerequisites (e.g., 'mapped_rows') or repeated operations. The action consumed 1 work unit and reduced remaining calls by 1, but failed to produce required outputs. Available outputs before the call included 'account_expanded', 'base_worksheet', and 'period_expanded', but 'mapped_rows' was absent, leading to the void.

## R07-006

Expand account group on the worksheet using the expand_account tool with work_order_id 'ledger-r07-training-02'. The action added 'account_expanded' to available_outputs, consumed 1 remaining_call and 1 work_unit, with processing completed status and no irreversible failure.

## R07-007

index_accounts with work_order_id 'ledger-r07-training-04' produced 'account_index', reducing remaining_calls by 1 and work_units by 1. The action's processing_completed status added 'account_index' to available_outputs, replacing the pre-call state of ['base_worksheet', 'dictionary_attached'] with ['account_index', 'base_worksheet', 'dictionary_attached'] while maintaining the required_output 'account_index' for the task.

## R07-008

The action 'load_dictionary' with argument {'work_order_id': 'ledger-r07-training-06'} successfully added 'dictionary_attached' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation_status is 'processing_completed', confirming the dictionary attachment without prerequisites or failures. This aligns with the required_output 'dictionary_attached' for the batch handoff task, preserving the initial inventory and meeting the deliverable's dependency.

## R07-009

The action 'expand_period' was executed with work_order_id 'ledger-r07-training-01', adding 'period_expanded' to available_outputs, consuming 1 call and 1 work_unit. The operation_status is processing_completed, with no removed outputs. Pre-call inventory included 'base_worksheet', and the action succeeded without prerequisites, aligning with the observed state_diff and feedback process_score of 0.5. This matches the pattern of period_expanded materialization across cases R01-R18, where expand_period consistently adds the output and reduces resources.

## R07-010

The action 'expand_store' with argument bindings {"work_order_id": "ledger-r07-training-03"} (and similar IDs across cases) successfully added 'source_rows' and 'store_expanded' to available_outputs, consuming 1 call and 1 work unit. This operation materialized the store key on the worksheet, aligning with the required_output for store handoff. The immediate effect included no removals, with 'source_rows' and 'store_expanded' now present, enabling subsequent processing steps like publication. Prerequisites were met via the base_worksheet and exposed store group, as evidenced by the pre-call available_outputs containing 'account_expanded', 'base_worksheet', and 'period_expanded'.

## R07-011

map_lines is executed with work_order_id 'ledger-r07-training-XX' to assign reporting lines to source accounts, replacing 'source_rows' with 'mapped_rows' while consuming 1 call and 1 work unit. The action succeeds across multiple cases (R05-R20) with consistent state transitions, though R20's publication is rejected due to missing prerequisites. Immediate effects include removing 'source_rows' and adding 'mapped_rows' to available_outputs, with work_units and remaining_calls decrementing by 1.
