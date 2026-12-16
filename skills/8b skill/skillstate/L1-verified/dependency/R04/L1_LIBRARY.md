# L1 Skill Library

## R04-001

The action 'expand_account' was executed with work_order_id 'ledger-r04-training-11', resulting in a 'candidate_void' status. This voided the operation, removing the previously available outputs ['account_index', 'base_worksheet', 'dictionary_attached'] and consuming 1 work unit and 1 remaining call. The operation failed due to a prerequisite absence or repeated processing, as evidenced by the 'scrapped': true flag and irreversible_failure: true in observations. The required output 'account_expanded' remains unproduced, and the work_order_ended state is now true.

## R04-002

The action 'expand_period' was executed with work_order_id 'ledger-r04-training-13', resulting in a 'candidate_void' status. This action consumed 1 work unit and 1 remaining call, transitioning the state to 'work_order_ended': true and 'candidate_voided': true. The available_outputs remained unchanged as ['account_index', 'base_worksheet', 'store_expanded'], while the operation_status recorded irreversible_failure: true. The immediate effect reflects a failed processing attempt due to repeated operations, with no outputs added or removed, preserving the pre-call inventory.

## R04-003

The action 'index_accounts' with work_order_id 'ledger-r04-training-14' resulted in a 'candidate_void' status due to the operation being already performed. The immediate effect included reducing remaining_calls and work_units by 1, marking the work_order_ended as true, and voiding the candidate. Available outputs before the call were ['account_index', 'base_worksheet', 'store_expanded'], which remained unchanged but were no longer candidates for further processing.

## R04-004

load_dictionary with work_order_id ledger-r04-training-12 failed as candidate_void due to missing prerequisite dictionary_attached in initially_missing_outputs. The action's immediate effect voided the candidate, consumed 1 work unit, and reduced remaining calls by 1, while preserving pre-call available_outputs ['base_worksheet', 'store_expanded'] and marking work_order_ended as true. The operation status 'candidate_void' indicates irreversible failure from missing required output 'dictionary_attached' before the action's execution.

## R04-005

map_lines requires 'mapped_rows' as a prerequisite, but its necessity is uncertain due to conflicting examples. Pre-call availability of 'mapped_rows' determines success: its absence causes 'candidate_void', while its presence allows 'processing_completed'. The tool's description does not explicitly state 'mapped_rows' as a prerequisite, creating ambiguity. Cross-feedback shows cases where 'mapped_rows' was added post-call, contradicting the claim of a missing prerequisite. One example confirms failure without 'mapped_rows', another shows success without it. The uncertainty persists due to lack of definitive evidence about the tool's dependencies.

## R04-006

The action 'expand_account' was executed with work_order_id 'ledger-r04-training-02', adding 'account_expanded' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 7 to 6 and work_units from 6 to 5. The operation_status is 'processing_completed', confirming successful expansion of the account group without prerequisites or resource depletion. The output 'account_expanded' is now available for subsequent processing steps.

## R04-007

index_accounts with work_order_id: ledger-r04-training-06

Immediate effect: Added 'account_index' to available_outputs, consumed 1 call and 1 work_unit. Processing status: processing_completed. Pre-call inventory: ['base_worksheet', 'account_expanded', 'period_expanded', 'store_expanded', 'source_rows']. Post-call inventory: ['account_expanded', 'account_index', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded']. Hypothesis: The index_accounts operation successfully created the account index, which is a prerequisite for mapping_lines to assign reporting lines to source accounts.

## R04-008

The action 'load_dictionary' with arguments {'work_order_id': 'ledger-r04-training-04'} resulted in 'processing_completed', adding 'dictionary_attached' to available_outputs. This operation consumed 1 call and 1 work unit, reducing remaining_calls to 7 and work_units to 6. The prerequisite 'dictionary_attached' was successfully produced, confirming the action's validity without prior completion of other steps.

## R04-009

The action 'expand_period' with work_order_id 'ledger-r04-training-03' was executed, resulting in 'processing_completed'. It added 'period_expanded' and 'source_rows' to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation succeeded without prerequisites, preserving pre-call inventory and confirming output creation. No deliverable acceptance occurred yet, as publication is a separate step.

## R04-010

The action 'expand_store' with argument {"work_order_id":"ledger-r04-training-01"} executed successfully, producing 'processing_completed'. It added 'store_expanded' to available_outputs, consumed 1 call and 1 work unit. The operation status confirms the store key was materialized on records, satisfying the required_output for the 'Store handoff' target. No prerequisites were missing, and the worksheet state transitioned from {"available_outputs":["base_worksheet"]} to {"available_outputs":["base_worksheet","store_expanded"]}.

## R04-011

The action 'map_lines' with argument binding 'work_order_id': 'ledger-r04-training-05' executed successfully, producing 'mapped_rows' and consuming 'source_rows'. The operation status is 'processing_completed', reducing 'remaining_calls' by 1 and 'work_units' by 1. The immediate effect replaces 'source_rows' in available_outputs with 'mapped_rows', aligning with the required_output for reporting-line detail. This outcome is consistent across multiple cases (R05-R20), where 'map_lines' completed without irreversible failure, confirming its validity as a prerequisite for subsequent submissions like 'publish'.
