# L1 Skill Library

## W01-001

Analyze the failure of 'assemble_unit' due to missing prerequisites. The action 'assemble_unit' was attempted on work_order_id 'w01-suite-W01-training-R13' and 'w01-suite-W01-training-R14', both resulting in 'candidate_void' status. Pre-call inventory lacked required outputs like 'output:form_core' (R13) or 'output:shape_joint' (R14), despite 'output:treat_core' being present in R14. The operation consumed 5 (R13) or 4 (R14) work_units and reduced remaining_calls by 1. Feedback indicates 'missing_processing_prerequisite' as the terminal_cause, with process_scores of 0.5 and 0.4 respectively. Hypothesis: 'assemble_unit' requires 'output:form_core' or 'output:shape_joint' (depending on case) as prerequisites, absent in pre-call inventory.

## W01-002

The action 'form_core' was executed, resulting in a 'candidate_void' status due to a missing processing prerequisite. The work_order_ended flag was set to true, work_units decreased by 1 (to 21), and remaining_calls reduced by 1 (to 28). The available_outputs before the call included 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint', but 'output:form_core' was absent, leading to the failure. The terminal_cause indicated 'missing_processing_prerequisite', and the workpiece was scrapped. The operation_status remained 'candidate_void' with no successful processing completed.

## W01-003

package_unit failed due to missing prerequisites, resulting in a candidate_void status. The action was attempted with work_order_id 'w01-suite-W01-training-R17', but the required output 'output:package_unit' could not be produced because earlier processing steps were incomplete. The available_outputs before the call included 'output:form_core' and 'output:treat_core' (from starting_stock), but critical dependencies like 'output:assemble_unit' or 'output:calibrate_bench' may have been unmet. The operation consumed 1 work unit and 1 call, leaving 19 work_units and 27 remaining_calls. The terminal_cause indicated 'missing_processing_prerequisite', confirming the failure was due to unfulfilled dependencies rather than resource depletion or repeated operations.

## W01-004

The action 'shape_joint' was executed but resulted in a 'candidate_void' status due to a missing processing prerequisite. Before the call, the available outputs were ['output:calibrate_bench', 'output:form_core', 'output:treat_core'], but the required input for 'shape_joint' (likely 'form_core') was not properly fulfilled, leading to irreversible failure. The work order ended with 21 work units remaining and 28 calls left, confirming the operation could not proceed.

## W01-005

The 'tune_unit' action was attempted on work_order_id 'w01-suite-W01-training-R15' and 'w01-suite-W01-training-R16', resulting in a 'candidate_void' status due to missing processing prerequisites. Before the call, available_outputs included ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core'] (for R15) and ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'] (for R16). The operation failed with 'terminal_cause': 'missing_processing_prerequisite', consuming 1 call and 1 work unit, leaving work_units at 18 (R15) and 20 (R16). No outputs were added, and the work_order_ended flag was set to true. The prerequisite likely involved unmet dependencies not listed in starting_stock, such as intermediate steps like 'assemble_unit' or 'package_unit' not being completed before 'tune_unit'.

## W01-006

activate_joint was executed, producing output:activate_joint. The action consumed 1 work unit and 1 remaining call. Available_outputs now include 'output:activate_joint', while 'output:form_core' and 'output:treat_core' persist. The operation_status is 'processing_completed', with no failures recorded. Resource deductions align with expected costs for this task.

## W01-007

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W01-training-R05', producing 'output:assemble_unit' and consuming 1 work unit and 1 call. This added the assembly-station output to available_outputs, reducing remaining_calls to 28 and work_units to 20. The operation succeeded without irreversible failure, aligning with consistent resource deltas and output additions across similar cases.

## W01-008

The action 'calibrate_bench' with argument `work_order_id` from the opening state successfully produces 'output:calibrate_bench', reducing remaining_calls by 1 and work_units by 1. Immediate effect: added 'output:calibrate_bench', removed none. Hypothesis: If a work order's starting_stock includes required inputs and has sufficient work_units/calls, calibrate_bench will complete with 'processing_completed' status, adding the calibrated fixture output to available_outputs.

## W01-009

The action 'form_core' was executed with work_order_id 'w01-suite-W01-training-R02', producing 'output:form_core' and consuming 1 work unit. This resulted in processing_completed status, adding 'output:form_core' to available_outputs, reducing remaining_calls by 1, and work_units by 1. No failures recorded; the operation successfully advanced the work order toward its target.

## W01-010

The action 'package_unit' was executed with work_order_id 'w01-suite-W01-training-R08'. It added 'output:package_unit' to available_outputs, consumed 1 remaining_call and 1 work_unit. The operation succeeded (processing_completed) with a process_score of 0.833. Prerequisites included the presence of 'output:package_unit' (not listed in starting_stock, implying prior unrecorded processing). The submission_tool 'deliver' remains untriggered, as the required_output 'delivered' is not yet achieved. Inventory now includes 'output:package_unit' alongside existing outputs like 'output:treat_core' and 'output:form_core', but missing intermediate steps like 'assemble_unit' and 'calibrate_bench' suggest incomplete processing for full product qualification.

## W01-011

The action 'shape_joint' was executed on work_order_id 'w01-suite-W01-training-R04', producing 'output:shape_joint' with a process_score of 0.5 and reward 1. This added the shaped joint output to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. The operation status was 'processing_completed', with no failures or resource depletion. Prerequisites (activated joint output) were confirmed in starting_stock, and the action's output is now available for subsequent steps.

## W01-012

Process the core-treatment station to produce the treated core output, consuming 1 work unit and 1 call, while adding 'output:treat_core' to available_outputs. This action is confirmed across multiple work orders (R01, R10, R13, R15, R18, R19, R20) with consistent resource deductions and output addition, indicating a reliable prerequisite for subsequent assembly or delivery steps.

## W01-013

tune_unit was executed on work_order_id 'w01-suite-W01-training-R07', adding 'output:tune_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, with no failures. The pre-call inventory included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core'. The action's success is confirmed by the irreversible_failure flag remaining false, and the output is now available for subsequent processing or submission. The hypothesis is that the presence of required inputs (treated core, formed core, activated joint) and sufficient work units (21 → 20) enabled the tuning operation to complete without prerequisites missing.

## W01-014

The deliver action was executed with work_order_id 'w01-suite-W01-training-R08', resulting in publication_accepted. This action removed 'output:assemble_unit', 'output:calibrate_bench', 'output:package_unit', and 'output:tune_unit' from available_outputs, decremented remaining_calls by 1, and set work_order_ended to true. The submission tool 'deliver' confirmed all required outputs (treated_core, formed_core, activate_joint) were present in starting_stock, and the product met delivery acceptance criteria with 5/5 new_required_outputs_completed. No work units were spent on this final step.

## W01-015

The action 'finish_work_order' was executed using the submission tool 'finish_work_order' on work orders ending in 'publication_accepted'. The immediate effect included transitioning the work_order_ended state to true, reducing remaining_calls by 1, and maintaining work_units at 20/18/17/18. The available_outputs prior to submission included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core', and optionally 'output:calibrate_bench'/'output:tune_unit', satisfying the required_output 'product-luma'/'product-nova' prerequisites. The operation_status 'publication_accepted' confirmed successful delivery acceptance without resource depletion or prerequisite failures.

## W01-016

The action 'deliver' was executed with work_order_id 'w01-suite-W01-training-R20', resulting in 'publication_rejected'. Available outputs before delivery included ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], but submission failed. Remaining calls decreased by 1 (26→25), work_units remained at 18, and the work_order_ended flag was set to true. The rejection suggests missing prerequisites or invalid submission, despite completed processing steps. Hypothesis: The deliverable lacked required outputs or failed acceptance criteria, as 'correct_submission' was false and 'new_required_outputs_completed' (6/7) indicated incomplete fulfillment of the target.

## W01-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W01-training-R18' and 'w01-suite-W01-training-R19', resulting in 'publication_rejected' status. Available outputs before submission included 'output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core' (for R18) and additional 'output:assemble_unit' (for R19). The rejection indicates missing prerequisites for the required_output ('product-luma' or 'product-nova'), as the necessary processing steps (e.g., assemble_unit, tune_unit) were not completed. Hypothesis: The submission failed due to incomplete processing chains, as the required outputs for product qualification were absent from available_outputs, despite the activated joint being present.
