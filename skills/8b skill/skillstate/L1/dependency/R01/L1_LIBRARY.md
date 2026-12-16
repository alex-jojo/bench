# L1 Skill Library

## R01-001

The action 'expand_account' was executed with work_order_id 'ledger-r01-training-13', resulting in a 'candidate_void' status. Pre-call available_outputs included ['account_index', 'base_worksheet', 'period_expanded'], but 'account_expanded' was missing, leading to the void status. The immediate effect removed 'account_expanded' from available_outputs and marked the work_order_ended and candidate_voided as true, consuming 1 work unit and 1 remaining_call. Hypothesis: The failure to produce 'account_expanded' stems from missing prerequisites (e.g., unmet dependencies or prior operations) rather than resource depletion, as evidenced by the void status and unchanged work_units count.

## R01-002

The action 'expand_store' was executed with work_order_id 'ledger-r01-training-11', resulting in a 'candidate_void' status. This failure occurred due to the absence of required prerequisites, specifically the missing 'store_expanded' output, which was listed as initially missing. The operation consumed one remaining call and one work unit, transitioning the state to 'work_order_ended' and 'candidate_voided' with no outputs added or replaced. The failure confirms the necessity of 'store_expanded' for subsequent steps, as its absence directly invalidated the action.

## R01-003

The action 'index_accounts' with binding 'work_order_id': 'ledger-r01-training-14' resulted in a 'candidate_void' status. This voided the operation, marking the worksheet's 'candidate_voided' flag as true and reducing remaining calls and work units by 1. The available_outputs remained unchanged as ['account_index', 'base_worksheet', 'period_expanded'], with no new outputs added. The failure preserved pre-call inventory and recorded the void status, indicating an irreversible failure without specifying a missing prerequisite. The required output 'source_rows' remains unfulfilled, and the work_order_ended flag is now true.

## R01-004

load_dictionary was attempted with work_order_id 'ledger-r01-training-12', resulting in candidate_void status. The action removed 'dictionary_attached' from required outputs, consumed 1 work unit, and reduced remaining calls by 1. Available outputs now lack 'dictionary_attached' and include 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'. The operation failed due to missing prerequisites, as evidenced by the irreversible_failure flag and zero process score.

## R01-005

The action 'map_lines' was executed with work_order_id 'ledger-r01-training-15' and 'ledger-r01-training-16'. It resulted in 'candidate_void' status, voiding the candidate and ending the order. Immediate effects included removing 'mapped_rows' from available_outputs, decrementing remaining_calls by 1, and reducing work_units by 1. Both cases showed irreversible_failure=true, with no output creation. The operation failed due to missing prerequisites (e.g., 'source_rows') or repeated processing, as evidenced by the pre-call inventory and state_diff.

## R01-006

The action 'expand_account' was executed, adding 'account_expanded' and 'source_rows' to available_outputs, consuming 1 call and 1 work unit. This operation succeeded with 'processing_completed' status, as evidenced by the addition of these outputs in multiple cases (R03, R05, R08, R09, R10, R12, R16, R19, R20). The skill involves correctly applying the expand_account tool to materialize source account codes on the worksheet, a prerequisite for subsequent steps like mapping lines or publishing deliverables.

## R01-007

index_accounts

## R01-008

The action 'load_dictionary' was executed with work_order_id 'ledger-r01-training-04', adding 'dictionary_attached' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, with no errors recorded. The operation status is 'processing_completed', and the output 'dictionary_attached' is now present in the worksheet.

## R01-009

The action 'expand_period' was executed with work_order_id 'ledger-r01-training-01', adding 'period_expanded' to available_outputs. This reduced work_units by 1 (from 7 to 6) and remaining_calls by 1 (from 8 to 7), achieving processing_completed status. The output 'period_expanded' became available, fulfilling the required_output for the period handoff target.

## R01-010

The action 'expand_store' was executed, adding 'store_expanded' to available_outputs while consuming 1 call and 1 work unit. This operation succeeded (processing_completed) in all cases, materializing the store key on the worksheet. Pre-call inventory included 'base_worksheet' and other prerequisites, with no prior 'store_expanded' present. The effect replaces 'available_outputs' by adding 'store_expanded' and reduces remaining_calls and work_units by 1. Hypothesis: 'expand_store' completes successfully when 'base_worksheet' and required inputs are present, adding the store key without prerequisites beyond initial stock.

## R01-011

map_lines executed with work_order_id 'ledger-r01-training-05' and 'ledger-r01-training-06'... 'ledger-r01-training-20', producing mapped_rows and consuming source_rows across all cases. Immediate effect: added 'mapped_rows' (5 cases), removed 'source_rows' (5 cases), remaining_calls decreased by 1 (from 7 to 6), work_units decreased by 1 (from 5 to 4). Hypothesis: Presence of 'source_rows' in pre-call inventory (confirmed in all 5 cases) predicts processing_completed status for 'map_lines' action.
