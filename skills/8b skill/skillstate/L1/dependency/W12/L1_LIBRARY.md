# L1 Skill Library

## W12-001

The action 'assemble_unit' was attempted with work_order_id 'w01-suite-W12-training-R13', but failed as a 'candidate_void' due to a missing processing prerequisite. The pre-call inventory included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit', but lacked required inputs for 'assemble_unit' (e.g., 'form_core' or 'treat_core' may not have met dependencies). This resulted in the work_order_ended being set to true, work_units reduced by 1, and remaining_calls decreased by 1. The failure was confirmed via feedback with terminal_cause 'missing_processing_prerequisite', indicating a prerequisite was unmet before the action.

## W12-002

The action 'calibrate_bench' was executed with work_order_id 'w01-suite-W12-training-R14', resulting in a 'candidate_void' status due to a missing processing prerequisite. The calibrated fixture output was not produced, as the required inputs were incomplete, leading to the work order being scrapped. The available outputs before the call included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', and 'output:treat_core', but the 'calibrate_bench' tool's prerequisite was unmet, causing the operation to fail irreversibly. Hypothesis: The failure stems from an unmet prerequisite for 'calibrate_bench', as evidenced by the 'missing_processing_prerequisite' terminal cause and the absence of required inputs in the pre-call inventory.

## W12-003

The action 'form_core' was attempted with work_order_id 'w01-suite-W12-training-R11', but failed with status 'candidate_void' due to missing_processing_prerequisite. Pre-call available_outputs included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', but required inputs for 'form_core' (likely 'output:shape_joint' or others) were absent. This resulted in work_order_ended: true, work_units: 20, remaining_calls: 28, and the operation_status recorded as 'candidate_void' with irreversible_failure: true. The hypothesis is that the absence of prerequisite outputs (e.g., unprocessed core materials or unshaped joints) directly caused the voided operation.

## W12-004

package_unit failed due to missing prerequisites in both cases. Action: package_unit with work_order_id w01-suite-W12-training-R16/R17. Immediate effect: operation_status 'candidate_void' from irreversible_failure. State changes: work_order_ended (true), candidate_voided (true), work_units -1, remaining_calls -1. Available_outputs missing 'output:assemble_unit' in R17 and 'output:tune_unit' in R16. Hypothesis: package_unit requires all outputs in its acceptance rule (including assemble_unit/tune_unit) to succeed, but these were absent in respective cases.

## W12-005

The action 'shape_joint' was executed on work_order_id 'w01-suite-W12-training-R12', resulting in a 'candidate_void' status. The operation failed due to a missing processing prerequisite, as the required output 'output:shape_joint' was not produced. This action consumed 1 work unit and reduced remaining calls by 1. The pre-call inventory included 'output:assemble_unit', 'output:form_core', and 'output:treat_core', but lacked the necessary inputs for 'shape_joint' to succeed. The failure is confirmed by the terminal cause 'missing_processing_prerequisite', with no completed processing steps for the target output.

## W12-006

tune_unit was attempted with work_order_id 'w01-suite-W12-training-R15', but failed as a candidate_void due to missing_processing_prerequisite. The action removed 1 remaining_call and 1 work_unit, ending the work_order_ended flag. Available_outputs before the call included ['output:activate_joint','output:assemble_unit','output:form_core','output:shape_joint','output:treat_core'], but lacked 'output:tune_unit' required by the tune_unit tool. This absence triggered the irreversible_failure status, scrapping the workpiece with 6 work_units spent. The hypothesis is that the missing 'output:tune_unit' prerequisite directly caused the candidate_void outcome.

## W12-007

activate_joint was executed on work_order_id 'w01-suite-W12-training-R03', producing 'output:activate_joint' with a process_score of 0.5 and reward 1. The action consumed 1 work unit and 1 call, adding 'output:activate_joint' to available_outputs while maintaining other outputs like 'output:assemble_unit', 'output:form_core', and 'output:treat_core'. The operation_status is 'processing_completed', and the action's prerequisites were met based on the pre-call inventory containing no conflicting outputs.

## W12-008

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W12-training-R05', adding 'output:assemble_unit' to available_outputs. This consumed 1 remaining call and 1 work unit, reducing totals to 30 and 22 respectively. The operation succeeded with a process_score of 0.2857 and reward 1, confirming the assembly-station output as a valid intermediate product.

## W12-009

The calibrate_bench action was executed with work_order_id 'w01-suite-W12-training-R05', producing 'output:calibrate_bench'. This added the calibrated fixture output to available_outputs, reducing remaining_calls by 1 and work_units by 1. The operation_status is processing_completed with no failures, confirming the tool's successful calibration.

## W12-010

The action 'form_core' was executed with work_order_id 'w01-suite-W12-training-R02', producing 'output:form_core' and consuming 1 call and 1 work unit. This added 'output:form_core' to available_outputs while retaining 'output:treat_core', with no removals. The operation status is 'processing_completed', confirmed by state_diff showing remaining_calls reduced to 30 and work_units to 23. The prerequisite 'output:treat_core' was present pre-call, and no missing inputs were recorded.

## W12-011

The action 'package_unit' was executed with work_order_id 'w01-suite-W12-training-R08', adding 'output:package_unit' to available_outputs. This consumed 1 remaining_call and 1 work_unit, aligning with the tool's defined resource costs. The pre-call inventory included required inputs like 'output:activate_joint' and 'output:treat_core' from starting_stock, enabling successful processing. The operation_status is 'processing_completed', with no failures recorded. The hypothesis is that the packaging-station output meets the deliverable's acceptance criteria, pending final submission via the 'deliver' tool.

## W12-012

shape_joint execution analysis

Action: shape_joint
Arguments: {"work_order_id":"w01-suite-W12-training-R04"}
Immediate effect: operation_status: processing_completed, added: ["output:shape_joint"], removed: [], resource delta: work_units -1, remaining_calls -1

Prerequisites: output:activate_joint present in available_outputs (confirmed pre-call inventory)
Hypothesis: Presence of activate_joint and sufficient work_units (24→23) predicts successful shape_joint processing, adding output:shape_joint to available_outputs. Failed processing would retain pre-call inventory and record irreversible_failure. This case shows processing_completed with 0.5 process_score, confirming successful output generation without prerequisite depletion.

## W12-013

The action 'treat_core' successfully produced 'output:treat_core' across multiple work orders (W12-013 cases R01, R07, R10, R13, R15, R18, R20), reducing 'work_units' by 1 and 'remaining_calls' by 1 in each instance. The immediate effect added 'output:treat_core' to 'available_outputs' while maintaining no failures. The hypothesis is that the pre-call inventory (e.g., 'available_outputs' containing required inputs) and correct tool invocation ('treat_core') predict the 'processing_completed' status, as evidenced by consistent resource deductions and output addition.

## W12-014

The 'tune_unit' action was executed across multiple work orders, adding 'output:tune_unit' to available_outputs while consuming 1 remaining call and 1 work unit. This operation succeeded in all cases, with no failures reported, and consistently reduced resource counts without affecting other outputs. The hypothesis is that the presence of required prerequisites (e.g., 'output:activate_joint', 'output:treat_core') and sufficient work units enabled the processing to complete successfully, as evidenced by the uniform 'processing_completed' status and resource deductions across all instances.

## W12-015

Deliver the qualified product, ending the work order with publication acceptance. The deliver action successfully submitted the product, consuming one call and reducing remaining calls by one. The work_order_ended flag transitioned to true, and the product met delivery criteria. Available outputs remained unchanged but were marked as missing post-delivery, indicating successful consumption. Feedback confirmed task success with optimal call efficiency and no resource depletion.

## W12-016

finish_work_order with work_order_id: w01-suite-W12-training-R05

Immediate effect: publication_accepted

Pre-call inventory: available_outputs included all required outputs (output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, output:tune_unit), work_order_ended: false, remaining_calls: 26

Action bindings: {"work_order_id": "w01-suite-W12-training-R05"}

Post-call state: work_order_ended: true, remaining_calls: 25, operation_status: publication_accepted

## W12-017

Deliver action executed with work_order_id 'w01-suite-W12-training-R20' resulted in publication_rejected. Available outputs remained unchanged: ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit']. Work_order_ended set to true, remaining_calls decreased by 1, work_units unchanged at 19. Submission failed due to unmet delivery criteria despite completed processing steps.

## W12-018

The action 'finish_work_order' with work_order_id 'w01-suite-W12-training-R18' resulted in 'publication_rejected'. Pre-call available_outputs included ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], but the required 'product-orion' output was incomplete. The rejection followed a submission attempt missing critical processing steps, as indicated by the feedback's 'new_required_outputs_completed' (5/6) and 'correct_submission' (false).
