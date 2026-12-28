# L1 Skill Library

## R02-001

The action 'expand_account' with arguments {"work_order_id": "ledger-r02-training-13"} failed, resulting in "candidate_void". The required output "account_expanded" was missing from available_outputs before the call, which is critical for the deliverable. This voided the candidate, ending the work_order_ended and reducing work_units by 1. The available_outputs remained ["base_worksheet", "dictionary_attached", "period_expanded"], while "account_expanded" was absent. The failure is due to an unmet prerequisite, not resource depletion or repeated operations, as the tool was not applied. The immediate_effect confirms the operation status as "candidate_void" with no new outputs added.

## R02-002

The 'expand_store' tool was called with work_order_id 'ledger-r02-training-11', resulting in 'candidate_void' due to missing prerequisites. The operation voided the candidate, ending the work order with work_units reduced by 1 (from 5 to 4) and remaining_calls decreased by 1 (from 6 to 5). The 'store_expanded' output was not materialized, confirming the failure to meet the required_output 'store_expanded' as per the initial task requirements. The immediate_effect shows the operation_status as 'candidate_void', with no new outputs added, and the work_order_ended flag set to true.

## R02-003

The action 'index_accounts' was called with work_order_id 'ledger-r02-training-12', resulting in 'candidate_void' due to missing prerequisite 'account_index' in available_outputs. Pre-call inventory included ['account_expanded', 'base_worksheet', 'period_expanded', 'source_rows', 'store_expanded'], while 'account_index' was absent. This voided the candidate, reducing work_units by 1 and remaining_calls by 1. The failure indicates the required output 'account_index' was unavailability, not a resource depletion or repeated operation, as per the recorded 'process_score' of 0.0 and 'terminal.terminal.task_success' of false.

## R02-004

The action 'load_dictionary' with work_order_id 'ledger-r02-training-14' was executed, resulting in 'candidate_void' due to a missing prerequisite. Pre-call inventory included 'base_worksheet' and 'dictionary_attached'; post-call, 'dictionary_attached' remains, but 'period_expanded' is now available. The operation voided the candidate, reducing work_units by 1 and remaining_calls by 1. Feedback indicates a process_score of 0.25 and terminal failure (task_success: false), with 'source_rows' unfulfilled. The voided candidate status persists, and no outputs were replaced, though 'period_expanded' was newly added. The immediate effect aligns with a repeated operation or missing inventory, as per the voided candidate rule.

## R02-005

The action 'map_lines' with work_order_id 'ledger-r02-training-15' failed as 'candidate_void', voiding the only candidate and ending the order. This resulted in the removal of 'account_index' and 'dictionary_attached' from available_outputs, while 'base_worksheet', 'period_expanded', and 'store_expanded' remained. Resource costs included a -1 delta to 'work_units' and 'remaining_calls', with pre-call inventory showing 6 work_units and 6 remaining calls. The failure was confirmed by the 'candidate_voided' flag, indicating missing prerequisites or repeated operations. The same outcome occurred in case R16, where 'map_lines' also resulted in 'candidate_void' with similar inventory changes. The immediate effect aligns with the 'store_totals' required_output being unmet, as 'mapped_rows' and 'source_rows' were missing pre-call. A hypothesis: the voiding is due to missing 'account_expanded' or 'account_index' dependencies, which were absent in both cases.

## R02-006

The 'expand_account' tool was applied to nine work orders (R03, R05, R08, R09, R10, R12, R16, R19, R20) with work_order_id 'ledger-r02-training-XX', adding 'account_expanded' and 'source_rows' to available_outputs. Each call reduced remaining_calls by 1 and work_units by 1. Immediate effects included processing_completed for all, with publication_accepted for R03, R05, R08, R09, R10, R16, R19 (except R19 which was rejected), and R20 (rejected). The action materialized required outputs (account_expanded, source_rows, mapped_rows) but failed in R19 and R20 due to missing prerequisites or incorrect submissions.

## R02-007

The action `index_accounts` was executed for work_order_id `ledger-r02-training-04`, adding `account_index` to available outputs and consuming 1 work unit and 1 remaining call. This operation succeeded in all 9 cases, with `account_index` consistently appearing in available_outputs after the call. The tool's output was confirmed in 9 distinct workflows, each with unique work_order_ids, and no prerequisites were missing in the pre-call inventory. The immediate effect was the addition of `account_index` to the worksheet, with no conflicts or voids recorded. The operation status across all cases was `processing_completed`, and the output was validated in 9 separate contexts.

## R02-008

The action 'load_dictionary' was executed with the work_order_id 'ledger-r02-training-06', 'ledger-r02-training-09', 'ledger-r02-training-11', and 'ledger-r02-training-16'. It added the output 'dictionary_attached' to available_outputs in all cases, consuming 1 work unit and 1 remaining_call per invocation. The operation status was 'processing_completed' in each case, with no failures or voids recorded. The tool's application confirmed the presence of 'dictionary_attached' as a required output, aligning with the target to 'Hand off the worksheet with the correct account dictionary attached for this batch.' The immediate effect included adding 'dictionary_attached' and decrementing work_units and remaining_calls by 1 in each case.

## R02-009

The action 'expand_period' was applied to seven distinct work orders (R01-R08, R13-R18), each with unique work_order_ids, to materialize period keys. This operation added 'period_expanded' to available_outputs in all cases, consuming 1 call and 1 work unit per execution. Immediate effects included processing completion (status: processing_completed) and resource depletion. While some work orders (e.g., R18) failed submission due to missing prerequisites, the 'expand_period' tool consistently succeeded in expanding period groups. The required output 'period_expanded' was confirmed in all seven cases, with no overlapping dependencies or missing inputs in the pre-call inventory. A testable hypothesis is that the presence of 'base_worksheet' and 'dictionary_attached' in starting_stock enables 'expand_period' to materialize period keys without conflicts.

## R02-010

The 'expand_store' action was applied across seven cases (R02, R03, R08, R10, R12, R18, R20) with work_order_id arguments, adding 'store_expanded' to available_outputs in each. Each call consumed 1 remaining_call and 1 work_unit, resulting in 'processing_completed' status. The action successfully materialized store keys, but submission of 'store_expanded' failed in R18 (publication_rejected) despite successful processing. The key prerequisite was the 'base_worksheet' and 'dictionary_attached' from starting_stock, with 'store_expanded' directly enabling subsequent steps like 'aggregate' and 'publish' in other cases. A testable hypothesis: 'store_expanded' materialization depends on 'base_worksheet' presence and 'dictionary_attached' attachment, which were confirmed in all pre-call states.

## R02-011

The action 'map_lines' with work_order_id 'ledger-r02-training-05' removed 'source_rows' and added 'mapped_rows', reducing remaining_calls by 1 and work_units by 1. This operation succeeded in four cases (R05, R06, R10, R20), but R20's submission was rejected due to mismatched required_output 'source_rows' vs. generated 'mapped_rows'. The immediate effect consistently replaced 'source_rows' with 'mapped_rows' across 5 cases, with 3 successful publications (R05, R06, R10) and 1 failed submission (R20). The operation's success depends on 'source_rows' being present pre-call and 'mapped_rows' being the correct output for the target.
