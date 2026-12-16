# L1 Skill Library

## W03-001

assemble_unit with work_order_id w01-suite-W03-training-R13/R14 failed due to missing prerequisites. The action consumed 1 call and 1 work unit, reducing remaining calls to 26/27 and work units to 18/19. Available outputs before the call included output:activate_joint, calibrate_bench, shape_joint (R13) or form_core (R14), treat_core, and tune_unit. After the call, these outputs were missing, and the work_order_ended/candidate_voided flags turned true. The terminal cause was 'missing_processing_prerequisite', with process scores 0.5/0.4 indicating incomplete required outputs (3/2 of 5/4 total). The action's output 'output:assemble_unit' was not produced, and submission via finish_work_order was not attempted due to failed prerequisites.

## W03-002

form_core with work_order_id w01-suite-W03-training-R11 failed due to missing_processing_prerequisite. The action produced a candidate_void status, consuming 1 work unit and reducing remaining_calls by 1. Available_outputs before the call included output:activate_joint, output:calibrate_bench, output:shape_joint, and output:tune_unit, but the required inputs for form_core were incomplete. The terminal_cause indicates a prerequisite was missing, leading to a scrapped work_order with 20 work_units remaining.

## W03-003

package_unit failed due to missing prerequisites. The action was attempted with available_outputs including output:activate_joint, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, and output:tune_unit (R16) or output:assemble_unit (R17). However, the required processing prerequisites for package_unit were not fully met, resulting in a candidate_void status. The operation consumed 1 call and 1 work unit but failed due to missing_processing_prerequisite. The exact missing outputs depend on the unobserved dependencies required by the package_unit tool, which are not explicitly listed in the available_outputs.

## W03-004

Interpret the failure of the shape_joint action due to missing prerequisites. The action 'shape_joint' resulted in a 'candidate_void' status, indicating the required processing prerequisite was missing. The pre-call inventory lacked the necessary inputs for the joint-shaping station, leading to irreversible failure. The work order ended with 19 work units remaining, and the shaped joint output was not produced. The failure hypothesis attributes the outcome to the absence of required processing steps before attempting the shape_joint operation.

## W03-005

tune_unit failed due to system misattribution of prerequisite

## W03-006

The action 'activate_joint' was executed with work_order_id 'w01-suite-W03-training-R03', producing 'output:activate_joint' and consuming 1 call and 1 work unit. This added the activated joint output to available_outputs, reducing remaining_calls from 31 to 30 and work_units from 24 to 23. The operation_status is processing_completed, with no failures recorded. The action's effect is consistent across cases, incrementally contributing to downstream processing steps while maintaining resource tracking integrity.

## W03-007

assemble_unit with work_order_id: w01-suite-W03-training-R05 produced output:assemble_unit, consuming 1 call and 1 work unit. Pre-call available_outputs included output:activate_joint, output:form_core, output:shape_joint, output:treat_core. Post-call available_outputs added output:assemble_unit. Processing status: processing_completed. No prerequisites failed; operation succeeded via tool activation.

## W03-008

calibrate_bench was executed with work_order_id: w01-suite-W03-training-R06, producing output:calibrate_bench. This action consumed 1 work unit and 1 remaining call, adding the calibrated fixture output to available_outputs while preserving other inventory. The operation completed without irreversible failure, aligning with the tool's defined output and resource cost parameters.

## W03-009

form_core requires output:treat_core as a prerequisite. The counterexample confirms its necessity, but no other dependencies are specified in the evidence. The operation fails without treat_core, validating its requirement. Other factors may influence success, but they are not observed in the provided examples. The skill remains that treat_core is required for form_core execution, with no further dependencies specified in the evidence.

## W03-010

package_unit executed successfully, adding output:package_unit. Consumed 1 call and 1 work unit. Pre-call inventory included treated_core, formed_core, calibrate_bench, and all listed processing outputs except package_unit. Post-call inventory adds package_unit, reducing remaining_calls to 27 and work_units to 19. Feedback indicates processing completion with process_score 0.83 and reward 1. Hypothesis: Availability of required outputs (treated_core, formed_core, calibrate_bench) and sufficient work_units (20→19) enabled successful packaging, aligning with the observed processing_completed status.

## W03-011

The action 'shape_joint' completes successfully when 'output:activate_joint' is present in starting_stock, as evidenced by 9 consistent cases (R04, R05, R08, etc.) where this input existed pre-call. This prerequisite is necessary, as all successful executions relied on it, and sufficient, as no failures occurred with this condition. The operation consumes 1 call and 1 work unit, producing 'output:shape_joint' reliably. Uncertainty remains for 2 cases where 'output:activate_joint' was absent but the action was attempted, yielding no clear outcome. No other inputs or outputs appear to influence success, as cross-examination found no counterexamples. The hypothesis remains that 'shape_joint' succeeds if 'output:activate_joint' exists pre-call, with no need for additional prerequisites.

## W03-012

treat_core was executed on work_order_id 'w01-suite-W03-training-R01', producing 'output:treat_core'. This action consumed 1 work unit and 1 remaining call, adding the treated core output to available_outputs while preserving prior inventory. The operation_status is processing_completed with no irreversible failure, confirmed by state_diff showing 'output:treat_core' added and resource deltas applied.

## W03-013

The 'tune_unit' action produces 'output:tune_unit' and consumes 1 call and 1 work unit only when the 'calibrate_bench' output is present. If 'calibrate_bench' is missing, the action fails with 'candidate_void' status and no output added. This prerequisite is necessary but not sufficient, as other cases with 'calibrate_bench' show successful execution. The rule remains uncertain for scenarios with 'calibrate_bench' but failed outcomes, requiring further evidence.

## W03-014

The deliver action was executed with work_order_id 'w01-suite-W03-training-R08', resulting in publication_accepted. This action consumed 1 remaining_call, ended the work_order_ended state, and preserved available_outputs ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:package_unit', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'] before submission. The deliver tool's success confirmed 5 new_required_outputs_completed, with no output additions/removals recorded post-action.

## W03-015

The action 'finish_work_order' with work_order_id 'w01-suite-W03-training-R04' resulted in 'publication_accepted' by submitting the product-solis target. Pre-call available_outputs ['output:activate_joint', 'output:shape_joint'] met the required_output 'product-solis', triggering acceptance. The state transitioned to work_order_ended: true, remaining_calls: 28, work_units: 23. This aligns with the hypothesis that completing required outputs (activate_joint, shape_joint) enables submission, as evidenced by the observed 'publication_accepted' status and state changes.

## W03-016

Deliver action executed with publication_rejected outcome

Action: deliver
Arguments: {"work_order_id":"w01-suite-W03-training-R20"}
Immediate effect: publication_rejected (status: publication_rejected)
Pre-call inventory: available_outputs contained 7 items: output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core, output:tune_unit
Post-call state: work_order_ended: true, remaining_calls: 25, work_units: 18
Hypothesis: The deliver action failed due to missing prerequisite package_unit, which is required for delivery acceptance. The cross_feedback counterexample shows that deliver succeeded when package_unit was present, confirming its necessity. The original case lacked package_unit in pre-call inventory, while the post-call state shows it was not generated before deliver execution. This indicates package_unit is a required output for delivery acceptance, not present in the original work_order's available_outputs.

Testable pre-call condition: package_unit must be in available_outputs. Exact status name: publication_rejected. Uncertainty remains about other potential prerequisites not tested in this scenario.

## W03-017

The finish_work_order action's outcome is independent of the presence of the required_output (product-solis/product-luma) in available_outputs. Counterexamples show 'publication_accepted' occurs regardless of whether the required product is present. The true condition is that submission success depends on completing all necessary processing steps, not on the required_output's presence. Testable pre-call condition: all required processing steps must be completed; otherwise, 'publication_rejected' occurs.
