# L1 Skill Library

## W10-001

assemble_unit failed due to missing prerequisite output:assemble_unit. The action was attempted with available_outputs containing output:activate_joint, output:shape_joint, and output:treat_core, but the required output:assemble_unit was absent. This triggered a candidate_void status with irreversible_failure: true, indicating the operation could not proceed without the missing prerequisite. The work_order_ended and candidate_voided flags were set, consuming 1 remaining_call and 1 work_unit. The hypothesis is that the absence of output:assemble_unit directly caused the failure, as the tool's produces field explicitly lists it as the output.

## W10-002

The calibrate_bench action (work_order_id: w01-suite-W10-training-R14/R15) failed with 'candidate_void' status due to missing processing prerequisites. Both cases lacked required outputs: R14 missing 'assemble_unit' and R15 missing 'activate_joint'/'shape_joint', despite having 'treat_core'/'form_core' respectively. The tool's output 'output:calibrate_bench' was not generated, and the feedback indicated 'missing_processing_prerequisite' as the terminal cause. Available outputs before the call included 'output:form_core'/'output:treat_core' but not the required dependencies for calibration.

## W10-003

The claim that 'form_core' failed due to missing prerequisite 'output:form_core' is invalid. The tool's defined output 'output:form_core' was consistently added post-processing in all counterexamples, proving it self-generates. The failure must stem from unlisted input requirements, not output absence. The tool's description explicitly states it produces 'output:form_core', contradicting the prerequisite assertion. The action's success in adding 'output:form_core' refutes the failure claim, indicating the error lies elsewhere.

## W10-004

package_unit failed due to missing prerequisites. The action 'package_unit' was attempted but resulted in 'candidate_void' status. Pre-call available_outputs included 'form_core' and 'treat_core' (starting_stock), but required dependencies for packaging were unmet. Immediate effect: work_order_ended=true, candidate_voided=true, work_units=19, remaining_calls=27. Feedback indicates 'terminal_cause': 'missing_processing_prerequisite', with 4/6 required outputs completed. Hypothesis: Packaging failed because 'output:package_unit' prerequisite was not fulfilled, despite 'treat_core' and 'form_core' being present. Cross-feedback contradicts this: two counterexamples show 'package_unit' successfully produced 'output:package_unit', adding it to available_outputs. The failure was due to missing dependencies, not absence of 'output:package_unit'. Thus, the prerequisite was not the action's own output but other required outputs not fulfilled.

## W10-005

The action 'shape_joint' was executed with work_order_id 'w01-suite-W10-training-R12', but resulted in a 'candidate_void' status due to a missing processing prerequisite. The pre-call inventory included 'output:form_core' and 'output:treat_core' but lacked 'output:assemble_unit', which is required for the joint-shaping operation. The state transitioned to 'candidate_voided' with 21 work units remaining and 28 remaining calls. The failure is confirmed by the 'terminal_cause' field indicating 'missing_processing_prerequisite', and the operation cannot proceed without completing the missing prerequisite steps. Hypothesis: The absence of 'output:assemble_unit' in the pre-call available_outputs directly caused the candidate_void status, as the tool's required inputs were not fully met.

## W10-006

tune_unit failed due to unobserved prerequisites

Action: tune_unit
Arguments: {"work_order_id":"w01-suite-W10-training-R16"}
Immediate Effect: operation_status: candidate_void, work_order_ended: true, candidate_voided: true, remaining_calls: 28, work_units: 20. Available_outputs removed: ["output:activate_joint","output:assemble_unit","output:form_core","output:shape_joint","output:treat_core"]

Hypothesis: The failure stemmed from unmet processing dependencies not explicitly listed in the original claim. The tune_unit action produced its output but failed due to missing prerequisites (e.g., calibration or assembly outputs) or resource constraints. Work_units decreased by 1 (21 → 20), which is normal, but the candidate_void status indicates irreversible failure from unobserved dependencies. The hypothesis remains uncertain as no counterexamples fully resolve the cause.

## W10-007

The action 'activate_joint' successfully produces 'output:activate_joint', consuming 1 call and 1 work unit. This adds 'output:activate_joint' to available_outputs across all cases (R03, R07, R08, R13, R14, R15, R17, R19), with no failures recorded. The operation status is 'processing_completed', and the output is directly available for subsequent steps.

## W10-008

The action 'assemble_unit' requires both 'output:form_core' and 'output:treat_core' to be present in available_outputs prior to execution. This is confirmed by the successful case where both were present, and the counterexample where 'form_core' was missing, resulting in failure. The hypothesis that these two outputs enable the assembly operation is validated. The testable pre-call condition is the coexistence of 'form_core' and 'treat_core' in available_outputs. Status 'processing_completed' occurs when both are present; otherwise, it remains 'candidate_void'. Uncertainty persists regarding potential additional prerequisites not observed in the provided examples.

## W10-009

The action 'calibrate_bench' was executed with work_order_id 'w01-suite-W10-training-R06', consuming 3 calls and 3 work units. It produced 'output:calibrate_bench' but failed in two cases due to missing output or incorrect resource reduction. The revised rule specifies 3 work unit consumption and confirms output presence in available_outputs. Remaining_calls and work_units now decrease by 3, aligning with observed inventory changes. Uncertainty remains about exact dependency triggers for candidate_void status in edge cases.

## W10-010

The action 'form_core' successfully produces 'output:form_core' by consuming one work unit and a call, adding it to available_outputs while retaining 'output:treat_core'. This operation is consistently applied across cases with varying prerequisites, yielding a processing_completed status and resource deductions, indicating its role in core formation as a foundational step for subsequent assembly or product delivery tasks.

## W10-011

The action 'package_unit' requires the presence of 'form_core' in available_outputs to execute successfully. Without 'form_core', the operation fails with 'candidate_void' status. This prerequisite is necessary but not explicitly stated in the tool's description, inferred from the counterexample where 'form_core' was absent. The testable condition is: 'form_core' must be present before invoking 'package_unit' to avoid failure.

## W10-012

{"action":"shape_joint","arguments":{"work_order_id":"w01-suite-W10-training-R04"},"effect":{"operation_status":"processing_completed","added":["output:shape_joint"],"removed":[],"state_diff":[{"path":"/available_outputs","op":"added","after":"output:shape_joint"},{"path":"/remaining_calls","op":"delta","value":-1},{"path":"/work_units","op":"delta","value":-1}],"observations":{"operation":{"status":"processing_completed","irreversible_failure":false}}},"prerequisites":{"available_outputs":["output:activate_joint"]},"hypothesis":"Executing shape_joint on work_order_id w01-suite-W10-training-R04 produces output:shape_joint, consuming 1 call and 1 work unit, given output:activate_joint is present in starting_stock."}

## W10-013

treat_core was executed with work_order_id: w01-suite-W10-training-R01, adding output:treat_core to available_outputs. This action consumed 1 work unit and 1 remaining call, transitioning from available_outputs: [] to [output:treat_core]. The operation succeeded with processing_completed status, confirmed by state_diff and feedback.reward:1. The prerequisite inventory (empty available_outputs) and tool description (core-treatment station) align with the recorded output addition.

## W10-014

The action 'tune_unit' was executed with work_order_id 'w01-suite-W10-training-R07', resulting in the addition of 'output:tune_unit' to available_outputs. This consumed 1 work unit and 1 remaining call, transitioning the operation status to 'processing_completed'. The pre-call inventory included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', with 21 work units and 29 remaining calls. The post-call state reflects the successful production of the tuning-station output, validated by a process_score of 0.8 and reward of 1, without voiding the candidate or ending the work order.

## W10-015

deliver work_order_id:w01-suite-W10-training-R08

The deliver action's success depends on the presence of output:package_unit in available_outputs. In all in_bucket cases, package_unit was present, leading to publication_accepted. The cross_feedback counterexample lacked package_unit, resulting in publication_rejected. Thus, package_unit is a required prerequisite. Other outputs like activate_joint or treat_core are present in starting_stock but not explicitly tied to delivery success. The exact condition is: available_outputs must include output:package_unit. No other outputs are definitively required, leaving dependencies on other steps uncertain.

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

The deliver action's rejection stems from the absence of 'package_unit' in the pre-submission inventory, which is a required output for qualification. Cross-feedback examples confirm that 'package_unit' presence correlates with publication acceptance, invalidating claims of incomplete processing. The hypothesis that missing outputs caused rejection is supported by the original case's inventory lacking 'package_unit' while counterexamples included it. The required_output for delivery includes 'package_unit', which was absent in this instance. Testable pre-call condition: 'package_unit' must be in available_outputs. Uncertainty remains about other potential dependencies not observed in the provided examples.

## W10-018

The action 'finish_work_order' was executed for work_order_id 'w01-suite-W10-training-R18' and 'w01-suite-W10-training-R19', resulting in 'publication_rejected' status. Pre-call inventory for R18 included ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'], while R19 had an additional 'output:assemble_unit'. Both submissions lacked required outputs ('product-luma' and 'product-vela') and failed acceptance rules, despite partial processing steps. Work_units (21/20) and remaining_calls (29/28) were consumed, but the deliverables did not meet the target criteria.
