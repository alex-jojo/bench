# L1 Skill Library

## R12-001

The action 'expand_period' with work_order_id 'ledger-r12-training-13' failed as a 'candidate_void' due to missing prerequisites. The operation voided the only candidate, reducing work_units from 6 to 5 and remaining_calls from 6 to 5. Available_outputs included 'account_expanded', 'account_index', and 'base_worksheet' before the call, but 'period_expanded' (required_output) was absent. The failure likely stems from an unmet dependency, as 'period_expanded' was not in the initially_missing_outputs list but was required for the deliverable. Immediate effect: 'candidate_voided' was set to true, and 'period_expanded' remains unproduced. Hypothesis: The absence of 'period_expanded' in pre-call available_outputs indicates a missing prerequisite, though the exact cause remains unresolved by the evidence.

## R12-002

The 'expand_store' action with work_order_id 'ledger-r12-training-11' failed as a 'candidate_void', voiding the only candidate and ending the order. This occurred after the worksheet's available_outputs included 'base_worksheet', 'account_index', and 'dictionary_attached', but the required 'store_expanded' was missing. The immediate effect removed 'store_expanded' from available_outputs, depleted 1 work unit, and marked the work_order as ended. The failure likely stems from a missing prerequisite (e.g., unmaterialized store key) despite the worksheet containing the base_worksheet. Hypothesis: The absence of 'store_expanded' in pre-call inventory (initially_missing_outputs) directly caused the candidate void, as the required_output 'store_expanded' was not present in the starting_stock or derived outputs.

## R12-003

The action 'index_accounts' with work_order_id 'ledger-r12-training-14' failed, voiding the candidate. This triggered a state change where 'candidate_voided' became true, 'work_order_ended' was set to true, and 'work_units' decreased by 1. The operation status was 'candidate_void', and the required output 'source_rows' remained unmet. Available outputs after the call were ['account_expanded', 'account_index', 'base_worksheet'], with no new outputs added or removed. The failure was due to a missing prerequisite (likely 'source_rows'), as the operation could not complete. Immediate effect: candidate_voided, work_order_ended, and work_units reduced by 1.

## R12-004

The action 'load_dictionary' with work_order_id 'ledger-r12-training-12' failed, voiding the candidate. Pre-call available_outputs included 'account_expanded' and 'base_worksheet'; post-call, 'dictionary_attached' is missing. The operation status is 'candidate_void' due to missing prerequisite 'dictionary_attached', consuming 1 work unit and 1 remaining call. Immediate effect: 'dictionary_attached' is absent, and the work_order_ended is true. Hypothesis: Missing dictionary attachment (required_output) directly causes candidate voiding, as no alternative outputs exist to fulfill the 'dictionary_attached' requirement.

## R12-005

The action 'map_lines' was called for work orders R15 and R16, both resulting in 'candidate_void' due to missing prerequisites. In R15, 'dictionary_attached' and 'mapped_rows' were absent, while in R16, 'account_index', 'dictionary_attached', and 'mapped_rows' were missing. This voiding triggered work_order_ended, reduced work_units, and removed 'mapped_rows' (produced by 'map_lines'). The required_output 'store_totals' remained unachieved, with no submission. The immediate effect was voiding candidates, not due to depleted resources but missing inputs, as evidenced by 'initially_missing_outputs' in both cases. A hypothesis: missing 'dictionary_attached' (required for mapping) directly caused the voiding in both orders.

## R12-006

The 'expand_account' action was applied to seven distinct work orders (R01-R18), each adding 'account_expanded' to the available outputs while consuming one work unit and one remaining call. The operation succeeded in all cases, materializing 'account_expanded' as a new output and reducing work units from 7 to 6 across all instances. This action directly fulfilled the required_output for each work order, with no missing prerequisites or resource depletion observed. The immediate effect was the addition of 'account_expanded' to the worksheet, confirming its presence in all seven cases after the operation.

## R12-007

The action 'index_accounts' was called for work_order_id 'ledger-r12-training-06', adding 'account_index' to available_outputs. This consumed 1 work unit and 1 remaining call, resulting in 'processing_completed'. The output 'account_index' was added in four separate cases (R06, R09, R11, R16), with no removals or replacements. The operation status was confirmed as successful in all instances, with no irreversible failures. The immediate effect included the addition of 'account_index' and a delta of -1 to work_units and -1 to remaining_calls. The required_output 'account_index' was fulfilled, and the operation's success was recorded in the feedback with varying process_scores (0.25, 0.5, 0.0, 0.333). The hypothesis is that the presence of 'account_index' in available_outputs confirms the prerequisite for subsequent processing steps.

## R12-008

The 'load_dictionary' action was applied to work_order_ids ledger-r12-training-04 through ledger-r12-training-20, adding 'dictionary_attached' to available_outputs and reducing remaining_calls and work_units by 1 each. All calls resulted in 'processing_completed' with 'dictionary_attached' added, but submissions varied: R04, R05, R06, R07, R10, R15, R17, and R20 had publication_accepted or publication_rejected outcomes. Resource costs were minimal (1 work_unit per call), and the action's success depended on pre-call inventory of 'dictionary_attached' (always present in these cases). A testable hypothesis: if 'dictionary_attached' is missing in a work_order, 'load_dictionary' will fail, but in these cases, its presence was confirmed before the call.

## R12-009

The action 'expand_period' was applied to multiple work orders (R03, R05, R08, R09, R10, R12, R16, R19, R20) with the same work_order_id 'ledger-r12-training-03' and others, adding 'period_expanded' and 'source_rows' to available_outputs, reducing remaining_calls by 1 and work_units by 1 per call. Immediate effects included successful processing (processing_completed) for all cases, with 'period_expanded' and 'source_rows' added to outputs. Resource depletion occurred across all cases, with work_units dropping from 7 to 4 in R03 and 6 to 5 in R19. Publication outcomes varied (accepted/rejected), but the core action's effect was consistent: materializing period keys and source rows for downstream processing.

## R12-010

The action 'expand_store' was executed seven times across different work orders (R02, R03, R08, R10, R12, R18, R20), each time adding 'store_expanded' to available_outputs and consuming 1 work unit and 1 remaining call. Immediate effects included 'processing_completed' with 'store_expanded' added in all cases, while submissions varied in acceptance (e.g., publication_accepted for R02, publication_rejected for R18). Prerequisites were met via starting_stock and available_outputs, with no resource depletion or repeated operations. The key output 'store_expanded' was consistently materialized, though some work orders failed later submission steps due to missing inputs or incorrect formatting.

## R12-011

The 'map_lines' action was applied to five work orders (R05, R06, R07, R10, R20) with work_order_id arguments, removing 'source_rows' and adding 'mapped_rows' to available_outputs. Each call reduced remaining_calls by 1 and work_units by 1, resulting in 'processing_completed' status. The transformation replaced 'source_rows' (present in all pre-call states) with 'mapped_rows' (added in all post-call states), while 'account_expanded', 'account_index', 'base_worksheet', 'dictionary_attached', 'period_expanded', and 'store_expanded' remained unchanged. Publication outcomes varied (accepted/rejected), but the core processing effect was consistent across all cases.
