# L1 Skill Library

## W11-001

assemble_unit with work_order_id w01-suite-W11-training-R13 failed due to missing_processing_prerequisite. The action removed output:assemble_unit from available_outputs and marked the work_order_ended as true, but the candidate_voided status persisted. Pre-call inventory lacked required dependencies for assembly, resulting in irreversible_failure with 5 work_units spent. The operation_status remains candidate_void, and the submission_tool finish_work_order was not used.

## W11-002

The 'calibrate_bench' action was executed but failed with status 'candidate_void' due to a missing processing prerequisite. The work_order_ended became true, work_units decreased by 1 (to 20), and remaining_calls dropped by 1 (to 28). Available_outputs before the call included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', and 'output:treat_core', which were all removed post-action. The feedback indicates a terminal cause of 'missing_processing_prerequisite', suggesting an unmet dependency despite the 'treat_core' output being present in starting_stock. Hypothesis: The calibration bench failed because a required intermediate output (e.g., 'shape_joint' or 'form_core') was not completed before this step, even though 'treat_core' was available.

## W11-003

The action 'form_core' was executed with work_order_id 'w01-suite-W11-training-R11', but failed due to a missing_processing_prerequisite. The pre-call available_outputs included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', but lacked required inputs for 'form_core'. The operation status became 'candidate_void', ending the work order. Resource costs: 1 remaining_call and 1 work_unit consumed. The output 'output:form_core' was not produced, and available_outputs were unchanged. The failure is attributed to unmet prerequisites, not resource depletion or repeated operations.

## W11-004

The 'package_unit' action failed with 'candidate_void' status due to missing processing prerequisites. Both work orders (W11-004/R16 and W11-004/R17) attempted to execute 'package_unit' but were scrapped for 'missing_processing_prerequisite'. Pre-call inventory showed incomplete dependencies: R16 lacked 'form_core' and 'assemble_unit'; R17 lacked 'tune_unit' and 'calibrate_bench'. The action's prerequisite outputs were not fully available, leading to irreversible failure. Hypothesis: The packaging station requires all core-forming, joint-activation, and calibration steps to be completed before it can produce 'output:package_unit'.

## W11-005

shape_joint failed due to missing prerequisite
Action: shape_joint (work_order_id: w01-suite-W11-training-R12)
Immediate effect: operation_status=candidate_void, work_units=21, remaining_calls=28, work_order_ended=true
Pre-call inventory: available_outputs=[output:assemble_unit, output:form_core, output:treat_core]
Failure reason: missing_processing_prerequisite (required inputs for shape_joint not fulfilled)
Hypothesis: The action failed because the necessary inputs for joint-shaping (e.g., treated core or calibrated fixture) were absent or not properly processed before invoking shape_joint.

## W11-006

The action 'treat_core' was executed with work_order_id 'w01-suite-W11-training-R20', but resulted in a 'candidate_void' status due to reprocessing an already completed operation. Pre-call inventory included 'output:treat_core' in starting_stock, yet the tool was reapplied, triggering irreversible failure. Immediate effect: 'candidate_voided' and 'work_order_ended' flags activated, work_units reduced by 1, remaining_calls decreased by 1. The treated core output was already present, making the operation redundant and void.

## W11-007

The action 'tune_unit' was executed but resulted in a 'candidate_void' status due to a missing processing prerequisite. Before the call, the available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'], but the required input for 'tune_unit' was absent. The operation consumed 1 remaining_call and 1 work_unit, leaving 26 calls and 18 work_units. The failure is confirmed by the terminal_cause 'missing_processing_prerequisite', indicating an unmet requirement for the action to succeed. The inventory before submission included the listed outputs, but the absence of the prerequisite output prevented completion.

## W11-008

activate_joint with work_order_id: w01-suite-W11-training-R03

Immediate effect: processing_completed, added output:output:activate_joint, remaining_calls:-1, work_units:-1. Pre-call inventory: available_outputs: [], post-call: available_outputs: [output:activate_joint]. No failures or resource depletion detected. Output produced matches required_output for this work_order_id.

## W11-009

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W11-training-R05', producing 'output:assemble_unit'. This added the assembly-station output to available_outputs, reducing work_units by 1 and remaining_calls by 1. The operation succeeded (processing_completed) as prerequisites like 'output:form_core' and 'output:treat_core' were present. Hypothesis: The presence of required inputs and valid state diffs (e.g., 'output:form_core' in available_outputs) predicts successful processing of 'assemble_unit' with confirmed resource deductions.

## W11-010

Calibrating the fixture to produce the calibrated fixture output, which adds 'output:calibrate_bench' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1.

## W11-011

The action 'form_core' was executed on work_order_id 'w01-suite-W11-training-R02', producing 'output:form_core' and consuming 1 work unit and 1 remaining call. Pre-call inventory included 'output:treat_core', and the operation succeeded with a process score of 0.5 and reward of 1, adding 'output:form_core' to available_outputs while reducing work_units from 24 to 23 and remaining_calls from 31 to 30.

## W11-012

Package the product unit using the packaging station, consuming one call and one work unit, and adding the packaging-station output to available_outputs. This action is confirmed across three work orders (R08-R10) with identical pre-call states, producing consistent post-action outcomes without submission or acceptance checks. The operation status is processing_completed, with no failures or voids recorded in the state_diff across all cases.

## W11-013

shape_joint execution completes with output addition and resource decrement for work_order_id w01-suite-W11-training-R04, R06, R07, R08, R09, R10, R11, R13, R15, R17, R18. Immediate effect: output:shape_joint added, remaining_calls -1, work_units -1. Prerequisite: output:activate_joint present in starting_stock. No failures recorded across 11 cases. All instances show processing_completed status with 0.0-1.0 process_score and reward 0-1. Inventory delta confirmed in state_diff for available_outputs and resource counts.

## W11-014

The 'treat_core' action was executed on work_order_id 'w01-suite-W11-training-R01', producing 'output:treat_core' with a processing_completed status. This action consumed 1 work unit and 1 remaining call, adding 'output:treat_core' to available_outputs while preserving other outputs like 'output:activate_joint'. The operation succeeded without irreversible failure, aligning with the required_output for the treated core task.

## W11-015

The action 'tune_unit' was executed on work_order_id 'w01-suite-W11-training-R07', adding 'output:tune_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, resulting in 'processing_completed' status. The operation succeeded across multiple cases (R07-R19) where 'tune_unit' was applied, consistently increasing available_outputs by 'output:tune_unit' while decrementing work_units and remaining_calls by 1, with no failures recorded.

## W11-016

The action 'deliver' with work_order_id 'w01-suite-W11-training-R08' resulted in 'publication_accepted'. The deliver tool submitted the product, ending the work order. Available outputs included 'output:activate_joint', 'output:form_core', 'output:treat_core', and others. Work units decreased by 5 (from 24 to 19), and remaining calls reduced by 1 (from 32 to 27). Feedback indicated a process score of 1.0 and task success, with all required outputs present and no errors detected.

## W11-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W11-training-R07', resulting in 'publication_accepted'. The work_order_ended flag transitioned to true, remaining_calls decreased by 1 (from 29 to 28), and work_units remained at 21. Available_outputs before submission included ['output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', 'output:tune_unit'], with no missing prerequisites. The submission tool 'finish_work_order' successfully validated the required_output 'product-orion' based on completed processing steps, fulfilling the target 'Produce one qualified product-orion product.'

## W11-018

deliver action failed due to missing required outputs for delivery acceptance. The deliver tool was called with work_order_id 'w01-suite-W11-training-R19', resulting in 'publication_rejected' status. Pre-call available_outputs included 'output:activate_joint', 'output:shape_joint', and others but lacked 'output:delivered' required by the target. The submission tool 'deliver' requires all processing steps (e.g., assemble_unit, package_unit) to complete the product, which were not fulfilled before this call. The immediate effect records the rejection with 'operation_status': 'publication_rejected' and 'correct_submission': false, indicating prerequisite outputs for delivery were missing.

## W11-019

finish_work_order with work_order_id w01-suite-W11-training-R18 resulted in publication_rejected. The action used the finish_work_order tool, reducing remaining_calls by 1 and marking work_order_ended as true. Available_outputs before submission included activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, and treat_core, but lacked product-orion. Feedback indicated correct_submission was false, with 3/4 required outputs completed. Hypothesis: Missing product-orion output caused rejection, as acceptance rules require all outputs in the target's acceptance rule.
