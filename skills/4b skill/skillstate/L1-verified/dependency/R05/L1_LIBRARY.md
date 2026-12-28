# L1 Skill Library

## R05-001

The action 'expand_period' with work_order_id 'ledger-r05-training-11' failed as a 'candidate_void', voiding the only candidate and ending the order. Pre-call inventory included 'base_worksheet', 'account_index', and 'dictionary_attached'; post-call, 'period_expanded' was missing, and 'candidate_voided' was set to true. Remaining calls decreased by 1 (from 6 to 5), work_units by 1 (from 5 to 4), and 'work_order_ended' was marked true. The failure likely stems from missing prerequisites (e.g., unmaterialized period key), as the required output 'period_expanded' was not achieved. Hypothesis: the period key was unavailable, preventing successful expansion.

## R05-002

The 'expand_store' action with work_order_id 'ledger-r05-training-13' resulted in 'candidate_void' due to prior supplier processing. Available outputs remained ['account_expanded', 'account_index', 'base_worksheet'], while work_units (6 → 5) and remaining_calls (6 → 5) decreased. The voided candidate indicates the operation was invalid, likely due to overlapping processing. Resource costs: 1 call, 1 work unit. No new outputs were added, and the work_order_ended flag was set to true. The failure stems from applying a tool already performed by the supplier, violating the 'single-use processing' rule.

## R05-003

The action 'index_accounts' does not void the candidate when prerequisites are missing, as evidenced by a counterexample where 'dictionary_attached' and 'source_rows' were absent yet the operation completed successfully without voiding. The original rule is invalid; missing prerequisites alone do not trigger 'candidate_void' status. The operation can proceed with incomplete dependencies, leaving 'candidate_voided' false. Required outputs must be completed before 'index_accounts' proceeds, but absence alone does not resolve the candidate. The revised rule must acknowledge that missing prerequisites are insufficient to void the candidate, as demonstrated by the counterexample. Direct dependencies remain uncertain, and the original skill's assertion is unsupported by the evidence. The skill's claim is contradicted by the cross-feedback example, where 'index_accounts' completed with missing dependencies without voiding the candidate. The revised rule should reflect that missing prerequisites do not necessarily void the candidate, as shown in the counterexample. The original rule is invalid, and the correct condition is that missing prerequisites do not automatically void the candidate. The skill's claim is contradicted by the evidence, and the revised rule must account for cases where prerequisites are missing yet the operation completes successfully.

## R05-004

The 'load_dictionary' action with work_order_id 'ledger-r05-training-12' failed as the required output 'dictionary_attached' was missing, voiding the candidate. This caused a decrement of 1 work_unit and 1 remaining_call, with 'dictionary_attached' not present in available_outputs. The failure occurred because the prerequisite 'dictionary_attached' was absent, leading to 'candidate_void' status, as the required output was not fulfilled before the call.

## R05-005

The action 'map_lines' with work_order_id 'ledger-r05-training-15' failed as a 'candidate_void' due to missing prerequisites. Before the call, 'dictionary_attached' was missing, voiding the candidate. Similarly, in 'ledger-r05-training-16', 'account_index' was missing, leading to the same outcome. Immediate effects: work_order_ended=True, candidate_voided=True, work_units=5 (R15) and 4 (R16). The required_output 'store_totals' remains unmet, with no submission. Hypothesis: Missing 'dictionary_attached' (R15) and 'account_index' (R16) are critical prerequisites for 'map_lines' to succeed. However, counterexamples show 'dictionary_attached' was present post-action (R15), contradicting the claim that its absence caused failure. The skill states missing prerequisites void the candidate, confirming the claim, but presence after the call does not negate the pre-call absence. Thus, the critical factor is the prerequisite's availability before the call, not its post-call status.

## R05-006

The 'expand_account' action was applied across seven cases (R01-R03, R08, R13-R18), each time adding 'account_expanded' to available_outputs while consuming 1 work unit and 1 remaining call. Immediate effects included 'processing_completed' in all instances, with 'account_expanded' replacing missing outputs in cases requiring it as a prerequisite. However, submission of 'store_expanded' in R18 failed with 'publication_rejected', indicating indirect dependencies not met despite successful processing. The action's success relied on the base_worksheet and initially missing 'account_expanded' being materialized through this operation.

## R05-007

The 'index_accounts' tool was applied to four work orders (R06, R09, R11, R16), adding 'account_index' to available outputs and reducing remaining calls (from 9 to 8) and work units (from 7 to 6) in each case. Three submissions (R06, R09, R16) succeeded with 'publication_accepted', while R11 failed with 'publication_rejected'. The tool's success depended on pre-existing 'base_worksheet' and 'source_rows' inventory, with 'account_index' becoming a shared output across all cases. A hypothesis: the presence of 'base_worksheet' and 'source_rows' in pre-call inventory is necessary for 'index_accounts' to produce 'account_index' without voiding the candidate.

## R05-008

The 'load_dictionary' action was executed for work_order_id 'ledger-r05-training-04' (case R04), adding 'dictionary_attached' to available_outputs while decrementing work_units by 1 and remaining_calls by 1. This action was repeated across 9 cases (R04-R20), each time successfully attaching the dictionary, reducing work_units and remaining_calls, and producing 'dictionary_attached' as a required output. The immediate effect was 'processing_completed' with no failures, confirming the dictionary's attachment as a prerequisite for subsequent tasks like 'map_lines' and 'aggregate'. A hypothesis: the presence of 'dictionary_attached' in available_outputs (pre-call count 0) directly enables processing steps requiring the account dictionary, validating its role as a critical input for deliverables like 'mapped_rows' and 'store_totals'.

## R05-009

The 'expand_period' action was applied to multiple work orders (R02, R03, R08, R10, R12, R18, R20) with work_order_id arguments, adding 'period_expanded' to available_outputs in each case. Each call consumed 1 remaining_call and 1 work_unit, resulting in 'processing_completed' status. The action materialized 'period_expanded' as a required output for period-handoff tasks, while other cases (e.g., R18) failed publication despite successful period expansion. Key resources: 7 work_orders, 7 remaining_calls, 7 work_units. Outputs: 'period_expanded' added to 7 cases, with 'account_expanded' and 'base_worksheet' persisting across all.

## R05-010

The 'expand_store' action was applied to multiple work orders (R03, R05, R08, R09, R10, R12, R16, R19, R20) to materialize store groups, adding 'source_rows' and 'store_expanded' outputs. Each call consumed 1 work unit and 1 remaining call, with 'processing_completed' status. Key outcomes: 'store_expanded' became available in all cases, 'source_rows' appeared in 7 cases, and 'store_totals' emerged in 2. The action succeeded in 8/9 cases, with 1 case (R19) failing to meet submission criteria. Immediate effects included 9 added outputs across 9 cases, 9 work unit decrements, and 9 call decrements. The 'store_expanded' output was critical for 8 cases, while 'source_rows' was required in 7. The hypothesis is that 'store_expanded' availability directly enables subsequent processing steps like 'aggregate' and 'map_lines' in 8/9 cases.

## R05-011

The 'map_lines' action was applied in five cases (R05, R06, R07, R10, R20), each time replacing 'source_rows' with 'mapped_rows' in available_outputs. This operation consumed 1 work unit and reduced remaining calls by 1 in each case. The action succeeded in all instances, with 'source_rows' removed and 'mapped_rows' added, confirming the processing of reporting lines for source accounts. Resource costs were minimal, with work_units decreasing from 5 to 4 in each case. The immediate effect was the replacement of source_rows with mapped_rows, aligning with the required_output for reporting-line detail tasks.
