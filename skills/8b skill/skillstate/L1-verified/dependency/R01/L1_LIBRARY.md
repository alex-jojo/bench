# L1 Skill Library

## R01-001

The action 'expand_account' was executed with work_order_id 'ledger-r01-training-13', resulting in a 'candidate_void' status. Pre-call available_outputs included ['account_index', 'base_worksheet', 'period_expanded'], but 'account_expanded' was missing, leading to the void status. The immediate effect removed 'account_expanded' from available_outputs and marked the work_order_ended and candidate_voided as true, consuming 1 work unit and 1 remaining_call. Hypothesis: The failure to produce 'account_expanded' stems from missing prerequisites (e.g., unmet dependencies or prior operations) rather than resource depletion, as evidenced by the void status and unchanged work_units count.

## R01-002

The action 'expand_store' requires the presence of 'store_expanded' as a prerequisite. Its absence directly causes 'candidate_void' status, confirming its necessity. This condition is consistently validated by failures where 'store_expanded' is missing and counterexamples where it is present, allowing successful processing. The failure in the original case confirms this dependency without requiring additional assumptions about other outputs or conditions.

## R01-003

The action 'index_accounts' completes without voiding the candidate when 'source_rows' exists. Counterexamples show it generates 'account_index' and preserves 'source_rows', refuting prior claims of 'candidate_void' or 'work_order_ended'. No prerequisites are required, and inventory remains intact. Uncertainty persists about other dependencies due to limited observations. The true condition is successful completion with available outputs, requiring no additional checks beyond presence of 'source_rows'.

## R01-004

load_dictionary was attempted with work_order_id 'ledger-r01-training-12', resulting in candidate_void status due to missing prerequisites. The operation failed irreversibly with zero process score, removing 'dictionary_attached' from required outputs. Pre-call conditions required 'dictionary_attached' to be present in available_outputs, which was absent. The action consumed 1 work unit and reduced remaining calls by 1, leaving 'account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', and 'store_expanded' as available outputs. The failure confirms that 'dictionary_attached' was a necessary prerequisite, not merely present or sufficient. No counterexamples contradict this condition, but uncertainty remains about alternative dependencies not observed in the examples.

## R01-005

The action 'map_lines' was executed with work_order_id 'ledger-r01-training-15' and 'ledger-r01-training-16'. It resulted in 'candidate_void' status, voiding the candidate and ending the order. Immediate effects included removing 'mapped_rows' from available_outputs, decrementing remaining_calls by 1, and reducing work_units by 1. Both cases showed irreversible_failure=true, with no output creation. The operation failed due to missing prerequisites (e.g., 'source_rows') or repeated processing, as evidenced by the pre-call inventory and state_diff.

## R01-006

The action 'expand_account' was executed, adding 'account_expanded' and 'source_rows' to available_outputs, consuming 1 call and 1 work unit. This operation succeeded with 'processing_completed' status, as evidenced by the addition of these outputs in multiple cases (R03, R05, R08, R09, R10, R12, R16, R19, R20). The skill involves correctly applying the expand_account tool to materialize source account codes on the worksheet, a prerequisite for subsequent steps like mapping lines or publishing deliverables.

## R01-007

index_accounts

## R01-008

The action 'load_dictionary' was executed with work_order_id 'ledger-r01-training-04', adding 'dictionary_attached' to available_outputs. This reduced remaining_calls by 1 and work_units by 1, with no errors recorded. The operation status is 'processing_completed', and the output 'dictionary_attached' is now present in the worksheet.

## R01-009

The action 'expand_period' with work_order_id 'ledger-r01-training-01' produces 'period_expanded' when executed with available 'base_worksheet', reducing work_units and remaining_calls by 1 each, achieving processing_completed status. This fulfills the period handoff target's required_output. Uncertainty persists in cases where predictions were null, indicating incomplete prerequisites or unobserved dependencies. No counterexamples exist to challenge this pattern. The action's success depends on the presence of 'base_worksheet' and sufficient resources, with no required additional inputs beyond the work_order_id parameter. The output 'period_expanded' is the sole direct prerequisite for the period handoff target. Other handoff targets remain unaffected by this action.

## R01-010

The action 'expand_store' was executed, adding 'store_expanded' to available_outputs while consuming 1 call and 1 work unit. This operation succeeded (processing_completed) in all cases, materializing the store key on the worksheet. Pre-call inventory included 'base_worksheet' and other prerequisites, with no prior 'store_expanded' present. The effect replaces 'available_outputs' by adding 'store_expanded' and reduces remaining_calls and work_units by 1. Hypothesis: 'expand_store' completes successfully when 'base_worksheet' and required inputs are present, adding the store key without prerequisites beyond initial stock.

## R01-011

map_lines executed with work_order_id 'ledger-r01-training-05' and 'ledger-r01-training-06'... 'ledger-r01-training-20', producing mapped_rows and consuming source_rows across all cases. Immediate effect: added 'mapped_rows' (5 cases), removed 'source_rows' (5 cases), remaining_calls decreased by 1 (from 7 to 6), work_units decreased by 1 (from 5 to 4). Hypothesis: Presence of 'source_rows' in pre-call inventory (confirmed in all 5 cases) predicts processing_completed status for 'map_lines' action.
