# L1 Skill Library

## W11-001

assemble_unit with work_order_id w01-suite-W11-training-R13 failed due to missing_processing_prerequisite. The action removed output:assemble_unit from available_outputs and marked the work_order_ended as true, but the candidate_voided status persisted. Pre-call inventory lacked required dependencies for assembly, resulting in irreversible_failure with 5 work_units spent. The operation_status remains candidate_void, and the submission_tool finish_work_order was not used.

## W11-002

The 'calibrate_bench' action was executed but failed with status 'candidate_void' due to a missing processing prerequisite. The work_order_ended became true, work_units decreased by 1 (to 20), and remaining_calls dropped by 1 (to 28). Available_outputs before the call included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', and 'output:treat_core', which were all removed post-action. The feedback indicates a terminal cause of 'missing_processing_prerequisite', suggesting an unmet dependency despite the 'treat_core' output being present in starting_stock. Hypothesis: The calibration bench failed because a required intermediate output (e.g., 'shape_joint' or 'form_core') was not completed before this step, even though 'treat_core' was available.

## W11-003

The action 'form_core' was executed with work_order_id 'w01-suite-W11-training-R11', but failed due to a missing_processing_prerequisite. The pre-call available_outputs included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', but lacked required inputs for 'form_core'. The operation status became 'candidate_void', ending the work order. Resource costs: 1 remaining_call and 1 work_unit consumed. The output 'output:form_core' was not produced, and available_outputs were unchanged. The failure is attributed to unmet prerequisites, not resource depletion or repeated operations.

## W11-004

The 'package_unit' action succeeds only when all prerequisite outputs are present. The initial hypothesis was correct: failures in W11-004/R16 and R17 stemmed from missing 'form_core', 'assemble_unit' (R16) and 'tune_unit', 'calibrate_bench' (R17). Counterexamples show successful execution when these outputs are available. Hypothesis: 'package_unit' requires 'form_core', 'assemble_unit', 'calibrate_bench', 'tune_unit', 'activate_joint', 'shape_joint', and 'treat_core' to be completed before producing 'output:package_unit'. The 'candidate_void' status arose from incomplete dependencies, not tool malfunction.

## W11-005

shape_joint failed due to unknown prerequisite
Action: shape_joint (work_order_id: w01-suite-W11-training-R12)
Immediate effect: operation_status=candidate_void, work_units=21, remaining_calls=28, work_order_ended=true
Pre-call inventory: available_outputs=[output:assemble_unit, output:form_core, output:treat_core]
Failure reason: missing_processing_prerequisite (required inputs for shape_joint not fulfilled)
Hypothesis: The action failed due to an unlisted prerequisite not specified in the public context. While 'treat_core' was present in some counterexamples, the public tool description for shape_joint does not explicitly state required inputs, making it impossible to verify the hypothesis about missing prerequisites.

Testable conditions: The failure cannot be attributed to known prerequisites like 'treat_core' or 'calibrate_bench' since the public context does not define shape_joint's input requirements. The absence of explicit prerequisites in the tool's description leaves the failure reason unresolved. Uncertainty remains about direct dependencies due to insufficient information.

## W11-006

The action 'treat_core' was executed with work_order_id 'w01-suite-W11-training-R20', but resulted in a 'candidate_void' status due to reprocessing an already completed operation. Pre-call inventory included 'output:treat_core' in starting_stock, yet the tool was reapplied, triggering irreversible failure. Immediate effect: 'candidate_voided' and 'work_order_ended' flags activated, work_units reduced by 1, remaining_calls decreased by 1. The treated core output was already present, making the operation redundant and void.

## W11-007

The action 'tune_unit' was executed but resulted in a 'candidate_void' status due to a missing processing prerequisite. Before the call, the available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'], but the required input for 'tune_unit' was absent. The operation consumed 1 remaining_call and 1 work_unit, leaving 26 calls and 18 work_units. The failure is confirmed by the terminal_cause 'missing_processing_prerequisite', indicating an unmet requirement for the action to succeed. The inventory before submission included the listed outputs, but the absence of the prerequisite output prevented completion.

## W11-008

activate_joint with work_order_id: w01-suite-W11-training-R03

Immediate effect: processing_completed, added output:output:activate_joint, remaining_calls:-1, work_units:-1. Pre-call inventory: available_outputs: [], post-call: available_outputs: [output:activate_joint]. No failures or resource depletion detected. Output produced matches required_output for this work_order_id.

Testable pre-call conditions: available_outputs must not include output:activate_joint. Exact status names: processing_completed. Uncertainty remains about dependencies when output:activate_joint is already present or when other outputs like output:treat_core exist. The tool's success depends on absence of output:activate_joint, not on other inventory states. No resource limits or work order binding failures observed in successful cases. Submission tool finish_work_order is valid for this work_order_id.

## W11-009

The action 'assemble_unit' succeeds when 'output:form_core' and 'output:treat_core' are present in available_outputs, with resource deductions. The cross_feedback counterexample failed due to missing 'output:form_core', confirming the hypothesis. Prerequisites are necessary but not sufficient; other factors may influence success. Uncertainty remains about alternative dependencies or hidden constraints not observed in examples.

## W11-010

Calibrating the fixture to produce the calibrated fixture output, which adds 'output:calibrate_bench' to available_outputs, consumes 1 work unit, and reduces remaining_calls by 1.

## W11-011

The action 'form_core' requires 'output:treat_core' as a prerequisite. Its execution adds 'output:form_core' to available_outputs, consumes 1 work unit, and 1 call. The counterexample shows failure when 'output:treat_core' is absent, confirming its necessity. Other outputs like 'output:activate_joint' or 'output:shape_joint' are irrelevant to this operation. The tool's success depends solely on 'output:treat_core' being present pre-call, with no other dependencies specified.

## W11-012

Package the product unit using the packaging station, consuming one call and one work unit, and adding the packaging-station output to available_outputs. This action is confirmed across three work orders (R08-R10) with identical pre-call states, producing consistent post-action outcomes without submission or acceptance checks. The operation status is processing_completed, with no failures or voids recorded in the state_diff across all cases.

## W11-013

shape_joint execution completes with output addition and resource decrement for work_order_id w01-suite-W11-training-R04, R06, R07, R08, R09, R10, R11, R13, R15, R17, R18. Immediate effect: output:shape_joint added, remaining_calls -1, work_units -1. Prerequisite: output:activate_joint present in starting_stock. No failures recorded across 11 cases. All instances show processing_completed status with 0.0-1.0 process_score and reward 0-1. Inventory delta confirmed in state_diff for available_outputs and resource counts.

## W11-014

The 'treat_core' action was executed on work_order_id 'w01-suite-W11-training-R01', producing 'output:treat_core' with a processing_completed status. This action consumed 1 work unit and 1 remaining call, adding 'output:treat_core' to available_outputs while preserving other outputs like 'output:activate_joint'. The operation succeeded without irreversible failure, aligning with the required_output for the treated core task. The cross_feedback counterexample is invalid as it references an operation_status not present in the original execution record, indicating a data inconsistency rather than a rule violation. The counts reflect 4 consistent cases and 1 unknown, with no valid counterexamples identified. The revised rule maintains the necessity of 'output:treat_core' as a required_output for its task, with no conflicting evidence. The remaining uncertainty pertains to the exact conditions triggering candidate_void status in unrelated test cases, which do not affect the validated execution of 'treat_core'.

## W11-015

The action 'tune_unit' was executed on work_order_id 'w01-suite-W11-training-R07', adding 'output:tune_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, resulting in 'processing_completed' status. The operation succeeded across multiple cases (R07-R19) where 'tune_unit' was applied, consistently increasing available_outputs by 'output:tune_unit' while decrementing work_units and remaining_calls by 1, with no failures recorded.

## W11-016

The action 'deliver' with work_order_id 'w01-suite-W11-training-R08' resulted in 'publication_accepted'. The deliver tool submitted the product, ending the work order. Available outputs included 'output:activate_joint', 'output:form_core', 'output:treat_core', and others. Work units decreased by 5 (from 24 to 19), and remaining calls reduced by 1 (from 32 to 27). Feedback indicated a process score of 1.0 and task success, with all required outputs present and no errors detected.

## W11-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W11-training-R07', resulting in 'publication_accepted'. The work_order_ended flag transitioned to true, remaining_calls decreased by 1 (from 29 to 28), and work_units remained at 21. Available_outputs before submission included ['output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', 'output:tune_unit'], with no missing prerequisites. The submission tool 'finish_work_order' successfully validated the required_output 'product-orion' based on completed processing steps, fulfilling the target 'Produce one qualified product-orion product.'

## W11-018

deliver action does not require 'output:delivered' for acceptance. Counterexamples show 'publication_accepted' status without this output, contradicting the claim. Delivery acceptance depends on completed processing steps (e.g., assemble_unit, package_unit) rather than a separate 'delivered' output. The hypothesis that 'delivered' is required is invalid. Required outputs are full processed components, not a distinct 'delivered' state. 'publication_rejected' likely stems from incomplete processing, not absence of 'delivered'.

## W11-019

finish_work_order with work_order_id w01-suite-W11-training-R18 resulted in publication_rejected. The action used the finish_work_order tool, reducing remaining_calls by 1 and marking work_order_ended as true. Available_outputs before submission included activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, and treat_core, but lacked product-orion. Feedback indicated correct_submission was false, with 3/4 required outputs completed. Hypothesis: Missing product-orion output caused rejection, as acceptance rules require all outputs in the target's acceptance rule.
