# L1 Skill Library

## R11-001

The 'expand_period' tool was called with work_order_id 'ledger-r11-training-13', resulting in 'candidate_void' status. Pre-call available_outputs included 'account_expanded', 'base_worksheet', and 'dictionary_attached'. The operation failed due to missing prerequisites, voiding the candidate and ending the work_order (work_units: 5, remaining_calls: 5). Required output 'period_expanded' was not achieved, with no new outputs added. Resource costs: 1 work_unit consumed, 1 remaining_call reduced. The failure is confirmed by the 'candidate_voided' flag and 'work_order_ended' state, with no subsequent submissions attempted.

## R11-002

The action 'expand_store' was called with work_order_id 'ledger-r11-training-11', but it resulted in 'candidate_void' due to a prerequisite failure. The operation voided the candidate, reducing work_units from 5 to 4 and remaining_calls from 6 to 5. Available outputs remained ['account_index', 'base_worksheet', 'dictionary_attached'], while 'store_expanded' (required_output) was not produced. The voiding occurred despite the pre-call inventory containing 'base_worksheet' and 'dictionary_attached', suggesting a missing input or repeated operation. Hypothesis: The 'expand_store' tool's prerequisite (e.g., 'store_key' or 'account_index') was unmet, preventing the expansion, as 'store_expanded' was not added to available_outputs.

## R11-003

The action 'index_accounts' with arguments {"work_order_id": "ledger-r11-training-12"} failed, voiding the candidate due to missing prerequisite 'account_index'. Pre-call available outputs included 'account_expanded' and 'base_worksheet', but 'account_index' was absent, preventing successful processing. Immediate effect: 'candidate_voided' became true, work_units decreased by 1 (to 4), and remaining_calls dropped to 5. Feedback confirmed 0.0 process score and irreversible failure. Hypothesis: The absence of 'account_index' in pre-call inventory (missing from 'initially_missing_outputs') directly caused the void, as the tool requires it to produce 'account_index'.

## R11-004

The action 'load_dictionary' with work_order_id 'ledger-r11-training-14' voided the candidate, ending the work order. Immediate effects: 'candidate_voided' set to true, 'work_units' reduced by 1 (to 5), 'remaining_calls' decreased by 1 (to 5), and 'work_order_ended' confirmed. The required output 'source_rows' remained unfulfilled, with 'dictionary_attached' and 'base_worksheet' as available outputs. Feedback: process_score 0.25, reward 0, and terminal task_success false due to voided candidate. No new outputs added; prerequisites for 'source_rows' were unmet, leading to irreversible failure.

## R11-005

The action 'map_lines' on work_order_id 'ledger-r11-training-15' and 'ledger-r11-training-16' resulted in 'candidate_void' due to missing prerequisites. Before the call, 'account_index' and 'dictionary_attached' were missing in both cases, causing the operation to fail. This voided the candidate, reduced work_units by 1, and ended the work_order. The required output 'store_totals' was not completed, with 'mapped_rows' not produced. The immediate effect included missing outputs and resource depletion, indicating unresolved dependencies for the deliverable.

## R11-006

The action 'expand_account' was applied to work orders R01-R18 with work_order_id 'ledger-r11-training-01' to 'ledger-r11-training-18'. This operation added 'account_expanded' to available_outputs in all cases, reducing work_units by 1 and remaining_calls by 1. Immediate effects included 'account_expanded' being added, with no removals. Prerequisites included the base_worksheet from starting_stock. Success depended on correct sequence (e.g., R01-R03 succeeded, but R18 failed due to missing 'period_expanded'). Hypothesis: 'account_expanded' requires 'base_worksheet' and proper tool order, with missing dependencies causing rejection in R18.

## R11-007

The action 'index_accounts' was applied across multiple work orders (R04, R05, R06, R07, R10, R11, R15, R17, R20) with varying work_order_ids, each time adding 'account_index' to available_outputs and consuming 1 call and 1 work unit. The operation status was 'processing_completed' in all cases, except R17 where 'aggregate' led to 'candidate_void' after 'index_accounts'. Key outputs included 'account_index', while 'dictionary_attached' and 'base_worksheet' were pre-existing. Resource costs were minimal, with work_units decreasing by 1 per call. The immediate effect consistently added 'account_index' and removed none, with no overlapping prerequisites across cases.

## R11-008

The 'load_dictionary' action was applied to four distinct work orders (R06, R09, R11, R16) with work_order_ids 'ledger-r11-training-06', 'ledger-r11-training-09', 'ledger-r11-training-11', and 'ledger-r11-training-16'. Each call added 'dictionary_attached' to available_outputs, reduced remaining_calls by 1 (from 9 to 8 in R06, 9 to 6 in R09, 8 to 7 in R11, 7 to 6 in R16), and consumed 1 work unit. All operations resulted in 'processing_completed' status. In R06 and R09, publication was accepted for 'mapped_rows' and 'dictionary_attached' respectively, while R11 and R16 failed to meet deliverables. The action's immediate effect was adding 'dictionary_attached' and decrementing resources, with no output removals.

## R11-009

The action 'expand_period' was applied to work_order_id 'ledger-r11-training-03', 'ledger-r11-training-05', 'ledger-r11-training-08', 'ledger-r11-training-09', 'ledger-r11-training-10', 'ledger-r11-training-12', 'ledger-r11-training-16', 'ledger-r11-training-19', and 'ledger-r11-training-20'. This operation added 'period_expanded' and 'source_rows' to available_outputs, reduced remaining_calls by 1 (from 9 to 6) and work_units by 1 (from 7 to 4) in each case. The operation_status was 'processing_completed' across all instances, with no failures. The immediate effect included no removed outputs, and the addition of two new outputs per case. Feedback scores varied (0.0–1.0), but the core outcome was successful processing with no voided candidates.

## R11-010

The action 'expand_store' was executed across seven work orders (R02-R20), adding 'store_expanded' to available_outputs in each case. Each invocation consumed one remaining_call and one work_unit, with all operations marked as 'processing_completed'. The action successfully materialized the store key in all seven cases, though subsequent submissions varied in acceptance (e.g., R18 failed publication). The immediate effect was consistent: 'store_expanded' was added, resources decreased, and no prerequisites were missing in the pre-call state.

## R11-011

The 'map_lines' action was applied to five work orders (R05, R06, R07, R10, R20) with work_order_id values, removing 'source_rows' and adding 'mapped_rows' to available_outputs. Each call reduced remaining_calls by 1 and work_units by 1. Processing status was 'processing_completed' for all, with no irreversible failures. Pre-call inventory confirmed 'source_rows' existed in all cases, and 'mapped_rows' was absent before the action. The operation's immediate effect replaced 'source_rows' with 'mapped_rows' in all five cases, aligning with the required_output 'mapped_rows' for reporting-line detail tasks. A testable hypothesis: if 'source_rows' is present in the pre-call inventory and 'mapped_rows' is absent, the 'map_lines' action will successfully replace 'source_rows' with 'mapped_rows' and reduce resources by 1 each.
