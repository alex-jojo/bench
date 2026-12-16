# L1 Skill Library

## W10-001

assemble_unit failed due to missing prerequisite output:assemble_unit. The action was attempted with available_outputs containing output:activate_joint, output:shape_joint, and output:treat_core, but the required output:assemble_unit was absent. This triggered a candidate_void status with irreversible_failure: true, indicating the operation could not proceed without the missing prerequisite. The work_order_ended and candidate_voided flags were set, consuming 1 remaining_call and 1 work_unit. The hypothesis is that the absence of output:assemble_unit directly caused the failure, as the tool's produces field explicitly lists it as the output.

## W10-002

The calibrate_bench action (work_order_id: w01-suite-W10-training-R14/R15) failed with 'candidate_void' status due to missing processing prerequisites. Both cases lacked required outputs: R14 missing 'assemble_unit' and R15 missing 'activate_joint'/'shape_joint', despite having 'treat_core'/'form_core' respectively. The tool's output 'output:calibrate_bench' was not generated, and the feedback indicated 'missing_processing_prerequisite' as the terminal cause. Available outputs before the call included 'output:form_core'/'output:treat_core' but not the required dependencies for calibration.

## W10-003

form_core failed due to missing prerequisite 'output:form_core'. The action 'form_core' was attempted with available outputs ['output:activate_joint', 'output:shape_joint'], but the required output 'output:form_core' was absent. This resulted in a 'candidate_void' status with 2 work units spent and 1 remaining call. The work order ended with 'work_order_ended': true and 'candidate_voided': true. No outputs were added, and the prerequisite 'output:form_core' remains unmet.

## W10-004

package_unit failed due to missing prerequisites. The action 'package_unit' was attempted with work_order_id 'w01-suite-W10-training-R17', but resulted in 'candidate_void' status. Pre-call available_outputs included 'output:form_core' and 'output:treat_core' (starting_stock), but required dependencies for packaging were unmet. Immediate effect: work_order_ended=true, candidate_voided=true, work_units=19, remaining_calls=27. Feedback indicates 'terminal_cause': 'missing_processing_prerequisite', with 4/6 required outputs completed. Hypothesis: Packaging failed because 'output:package_unit' prerequisite was not fulfilled, despite 'treat_core' and 'form_core' being present.

## W10-005

The action 'shape_joint' was executed with work_order_id 'w01-suite-W10-training-R12', but resulted in a 'candidate_void' status due to a missing processing prerequisite. The pre-call inventory included 'output:form_core' and 'output:treat_core' but lacked 'output:assemble_unit', which is required for the joint-shaping operation. The state transitioned to 'candidate_voided' with 21 work units remaining and 28 remaining calls. The failure is confirmed by the 'terminal_cause' field indicating 'missing_processing_prerequisite', and the operation cannot proceed without completing the missing prerequisite steps. Hypothesis: The absence of 'output:assemble_unit' in the pre-call available_outputs directly caused the candidate_void status, as the tool's required inputs were not fully met.

## W10-006

tune_unit failed due to missing prerequisite processing

Action: tune_unit
Arguments: {"work_order_id":"w01-suite-W10-training-R16"}
Immediate Effect: operation_status: candidate_void, work_order_ended: true, candidate_voided: true, remaining_calls: 28, work_units: 20. Available_outputs removed: ["output:activate_joint","output:assemble_unit","output:form_core","output:shape_joint","output:treat_core"]

Hypothesis: The pre-call inventory lacked required processing outputs (missing "output:tune_unit" prerequisite) and had insufficient work_units (21 → 20) after a failed attempt. The candidate_void status reflects the irreversible failure to complete the tuning-station output due to unmet processing dependencies.

## W10-007

The action 'activate_joint' successfully produces 'output:activate_joint', consuming 1 call and 1 work unit. This adds 'output:activate_joint' to available_outputs across all cases (R03, R07, R08, R13, R14, R15, R17, R19), with no failures recorded. The operation status is 'processing_completed', and the output is directly available for subsequent steps.

## W10-008

The action 'assemble_unit' was executed on work_order_id 'w01-suite-W10-training-R05', adding 'output:assemble_unit' to available_outputs. This consumed 1 call and 1 work unit, reducing remaining_calls from 30 to 29 and work_units from 23 to 22. The operation_status is processing_completed, with no failures. The hypothesis is that the presence of 'output:form_core' and 'output:treat_core' in pre-call available_outputs enabled the assembly operation, as these were the required inputs for the task. The action's success is confirmed by the added output and resource deductions, aligning with the observed state_diff.

## W10-009

The action 'calibrate_bench' was executed with work_order_id 'w01-suite-W10-training-R06', producing 'output:calibrate_bench'. This consumed one call and one work unit, adding the calibrated fixture output to available_outputs while reducing remaining_calls to 29 and work_units to 21.

## W10-010

The action 'form_core' successfully produces 'output:form_core' by consuming one work unit and a call, adding it to available_outputs while retaining 'output:treat_core'. This operation is consistently applied across cases with varying prerequisites, yielding a processing_completed status and resource deductions, indicating its role in core formation as a foundational step for subsequent assembly or product delivery tasks.

## W10-011

The action 'package_unit' was executed on work_order_id 'w01-suite-W10-training-R08', adding 'output:package_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, with processing status 'processing_completed' and no irreversible failure. The operation successfully produced the packaging-station output, maintaining the required inventory for subsequent delivery acceptance.

## W10-012

{"action":"shape_joint","arguments":{"work_order_id":"w01-suite-W10-training-R04"},"effect":{"operation_status":"processing_completed","added":["output:shape_joint"],"removed":[],"state_diff":[{"path":"/available_outputs","op":"added","after":"output:shape_joint"},{"path":"/remaining_calls","op":"delta","value":-1},{"path":"/work_units","op":"delta","value":-1}],"observations":{"operation":{"status":"processing_completed","irreversible_failure":false}}},"prerequisites":{"available_outputs":["output:activate_joint"]},"hypothesis":"Executing shape_joint on work_order_id w01-suite-W10-training-R04 produces output:shape_joint, consuming 1 call and 1 work unit, given output:activate_joint is present in starting_stock."}

## W10-013

treat_core was executed with work_order_id: w01-suite-W10-training-R01, adding output:treat_core to available_outputs. This action consumed 1 work unit and 1 remaining call, transitioning from available_outputs: [] to [output:treat_core]. The operation succeeded with processing_completed status, confirmed by state_diff and feedback.reward:1. The prerequisite inventory (empty available_outputs) and tool description (core-treatment station) align with the recorded output addition.

## W10-014

The action 'tune_unit' was executed with work_order_id 'w01-suite-W10-training-R07', resulting in the addition of 'output:tune_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, transitioning the operation status to 'processing_completed'. The pre-call inventory included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', with 21 work units and 29 remaining calls. The post-call state reflects the successful production of the tuning-station output, validated by a process_score of 0.8 and reward of 1, without voiding the candidate or ending the work order.

## W10-015

deliver work_order_id:w01-suite-W10-training-R08

Action: deliver
Arguments: {"work_order_id":"w01-suite-W10-training-R08"}
Immediate effect: operation_status:publication_accepted
Pre-call inventory: available_outputs=["output:activate_joint","output:assemble_unit","output:calibrate_bench","output:form_core","output:package_unit","output:shape_joint","output:treat_core","output:tune_unit"]
Post-call state: work_order_ended=true, remaining_calls=26, work_units=19
Outcome: publication_accepted with process_score=1.0 and correct_submission=true

## W10-016

finish_work_order with work_order_id w01-suite-W10-training-R06

Action: finish_work_order
Arguments: {"work_order_id":"w01-suite-W10-training-R06"}
Immediate Effect: operation_status: publication_accepted, work_order_ended: true, remaining_calls: 28, available_outputs: []
Pre-call Inventory: ["output:activate_joint","output:assemble_unit","output:calibrate_bench","output:form_core","output:shape_joint","output:treat_core"]
Post-call Inventory: []
Resource Cost: work_units: -3 (from 21 to 18)
Feedback: publication_accepted (process_score: 1.0, correct_submission: true, new_required_outputs_completed: 3/3)
Hypothesis: Submission succeeded due to complete required outputs [product-vela] and valid inventory state before final call.

## W10-017

Interpret deliver action outcome based on pre-submission inventory and feedback

Action: deliver
Arguments: {"work_order_id":"w01-suite-W10-training-R20"}
Immediate effect: publication_rejected

Pre-submission inventory: available_outputs contained 7 outputs (output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, output:tune_unit). Feedback indicates correct_submission: false, terminal_cause: publication_rejected. Hypothesis: Delivery failed due to incomplete processing (missing required outputs for qualification) despite available outputs, with no explicit prerequisite failure recorded.

## W10-018

The action 'finish_work_order' was executed for work_order_id 'w01-suite-W10-training-R18' and 'w01-suite-W10-training-R19', resulting in 'publication_rejected' status. Pre-call inventory for R18 included ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], while R19 had an additional 'output:assemble_unit'. Both submissions lacked required outputs ('product-luma' and 'product-vela') and failed acceptance rules, despite partial processing steps. Work_units (21/20) and remaining_calls (29/28) were consumed, but the deliverables did not meet the target criteria.
