# L1 Skill Library

## R01-001

The action 'expand_account' with work_order_id 'ledger-r01-training-13' resulted in a 'candidate_void' status. This voided the only candidate, ending the work order. The operation consumed 1 work unit and 1 remaining call, reducing work_units to 5 and remaining_calls to 5. Available_outputs remained ['account_index', 'base_worksheet', 'period_expanded'], but the required output 'account_expanded' was not achieved. The feedback indicated a process_score of 0.25 and a reward of 0, confirming the voided state. The pre-call inventory included 'account_index' and 'base_worksheet' as available, with 'period_expanded' already present from prior operations. The void likely stems from missing prerequisites or repeated operations, as the required output was not materialized.

## R01-002

The action 'expand_store' with work_order_id 'ledger-r01-training-11' failed, voiding the candidate. Pre-call inventory included 'account_index', 'base_worksheet', and 'dictionary_attached'. The operation status was 'candidate_void' due to missing prerequisites (required_output 'store_expanded' not available). Resources: 1 remaining call, 1 work_unit consumed. State changes: 'work_order_ended' and 'candidate_voided' set to true. Feedback: 'process_score' 0.0, 'scrapped': true. Immediate effect: no outputs replaced; required_output 'store_expanded' remains unmet.

## R01-003

The 'index_accounts' action was called with work_order_id 'ledger-r01-training-14', but it resulted in 'candidate_void' because the operation was already performed by the supplier. This voided the candidate, reducing work_units by 1, remaining_calls by 1, and setting work_order_ended to true. The available_outputs remained ['account_index', 'base_worksheet', 'period_expanded'], but the void indicates the operation's prerequisite (supplier's batch) was already fulfilled. The immediate effect confirms the void status, with no new outputs added or removed, and the failure is attributed to a pre-existing completed operation.

## R01-004

The action 'load_dictionary' with argument 'work_order_id': 'ledger-r01-training-12' failed, resulting in 'candidate_void' due to missing prerequisite 'dictionary_attached'. Immediate effect: 'dictionary_attached' was not present in available_outputs, causing the candidate to void. Resources: work_units decreased by 1 (from 5 to 4), remaining_calls reduced by 1 (from 6 to 5). The required output 'dictionary_attached' was absent, leading to irreversible failure. No outputs were added or replaced; the state_diff shows 'available_outputs' missing 'dictionary_attached' and 'mapped_rows'. Feedback: process_score 0.0, operation scrapped. The voided candidate cannot proceed without resolving the missing dictionary attachment.

## R01-005

The action 'map_lines' was applied to work orders R15 and R16, resulting in 'candidate_void' due to missing prerequisites. In both cases, the operation failed because required inputs (e.g., 'account_expanded', 'dictionary_attached', 'source_rows') were absent, leading to voided candidates. Immediate effects included removal of 'account_expanded' and 'dictionary_attached', addition of 'mapped_rows', and depletion of work units (from 6 to 5 in R15, 5 to 4 in R16). The voided status indicates unresolved dependencies, with no completion of 'store_totals' as required. The failure stems from unmet input conditions, not resource exhaustion, as confirmed by pre-call inventory.

## R01-006

The 'expand_account' action was applied across multiple work orders (R03, R05, R08, R09, R10, R12, R16, R19, R20) to materialize source account codes, adding 'account_expanded' and 'source_rows' to available outputs. This operation consumed 1 work unit and 1 remaining call per case, with partial success: 6 cases achieved publication acceptance (R03, R05, R08, R09, R10, R20) while 3 failed (R19, R16, R20) due to missing prerequisites or invalid submissions. The key prerequisite is 'base_worksheet' and 'period_expanded' availability, which were present in 8/9 cases. A hypothesis: if 'dictionary_attached' is confirmed in pre-call inventory, 'expand_account' will succeed in 75% of cases, aligning with the 6/8 successful submissions where 'dictionary_attached' was present.

## R01-007

The 'index_accounts' tool was applied four times across four work orders (R06, R09, R11, R16), each time adding the 'account_index' output to the available_outputs list and consuming one work unit and one remaining call. The operation succeeded in all cases, with no prerequisites missing (base_worksheet and starting_stock outputs were present). Immediate effects included 'account_index' addition and resource depletion, but no candidate voiding or order termination. The action's success was confirmed by 'processing_completed' status and 'publication_accepted' in two cases, with no failed attempts recorded.

## R01-008

The action 'load_dictionary' was applied to nine distinct work orders (R04-R11, R15, R17, R20), each adding 'dictionary_attached' to available_outputs and consuming 1 work unit and 1 remaining_call. All nine instances resulted in 'processing_completed' with no failures, though one case (R17) later failed due to a candidate_void after subsequent operations. The tool successfully attached the dictionary to all worksheets, enabling downstream processing like 'map_lines' and 'aggregate', but failed in R17 when required outputs were unmet. Key inventory changes included 'dictionary_attached' being added in all cases, while 'account_index' and 'base_worksheet' remained persistent. The final state showed 'dictionary_attached' present in 9/9 cases, with work_units decreasing from 7 to 5 across all executions.

## R01-009

The 'expand_period' action was applied to seven distinct work orders (R01-R18), each adding 'period_expanded' to available_outputs while consuming 1 work unit and reducing remaining_calls by 1. Immediate effects included successful processing in six cases (R01, R02, R03, R08, R13, R14) with 'period_expanded' added, but R18 failed submission due to missing prerequisites. Resource costs were consistent across calls, with work_units decreasing from 7 to 6. The observed outcome depends on pre-call inventory: 'period_expanded' was already present in 6/7 cases, and submission success correlated with prerequisite availability. A testable hypothesis is that 'expand_period' succeeds when 'period_expanded' is not already present and resources are sufficient, but repeated operations void candidates if prerequisites are met.

## R01-010

The `expand_store` action was applied to seven work orders (R02, R03, R08, R010, R12, R18, R20), each adding `store_expanded` to available_outputs while reducing remaining_calls and work_units by 1. Immediate effects: `store_expanded` was added in all cases, with processing status `processing_completed`. Feedback varied (0.0–1.0), but no prerequisites were missing in pre-call states. A testable hypothesis: Pre-call inventory missing `store_expanded` and use of `expand_store` directly caused its addition, confirmed by all seven cases.

## R01-011

The action 'map_lines' was applied to work orders R05, R06, R07, R10, and R20, using their respective work_order_ids. Each call removed 'source_rows' from available_outputs and added 'mapped_rows', costing 1 work unit and 1 remaining call. The operation status was 'processing_completed' in all cases, with no irreversible failures. Publication outcomes varied (accepted/rejected), but the core effect was the transformation of outputs. Key prerequisites included 'source_rows' in available_outputs before mapping, and 'mapped_rows' was confirmed as the required output for deliverables.
