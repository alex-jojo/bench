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

tune_unit failed due to missing prerequisite

Action: tune_unit
Arguments: {"work_order_id": "w01-suite-W03-training-R15"}
Immediate Effect: {
  "operation_status": "candidate_void",
  "state_diff": [
    {"path": "/candidate_voided", "op": "changed", "before": false, "after": true},
    {"path": "/remaining_calls", "op": "delta", "value": -1},
    {"path": "/work_order_ended", "op": "changed", "before": false, "after": true},
    {"path": "/work_units", "op": "delta", "value": -1}
  ],
  "observations": {
    "operation": {
      "status": "candidate_void",
      "irreversible_failure": true
    }
  },
  "inventory": {
    "available_before": ["output:activate_joint", "output:assemble_unit", "output:form_core", "output:shape_joint", "output:treat_core"],
    "missing_prerequisite": "output:tune_unit"
  }
}

Hypothesis: The tune_unit action failed because the required output "output:tune_unit" was not present in the available_outputs before execution, despite the treated core output being available. The prerequisite for this action was not fulfilled, leading to a candidate_void status with 5 work units spent and 1 remaining call.

## W03-006

The action 'activate_joint' was executed with work_order_id 'w01-suite-W03-training-R03', producing 'output:activate_joint' and consuming 1 call and 1 work unit. This added the activated joint output to available_outputs, reducing remaining_calls from 31 to 30 and work_units from 24 to 23. The operation_status is processing_completed, with no failures recorded. The action's effect is consistent across cases, incrementally contributing to downstream processing steps while maintaining resource tracking integrity.

## W03-007

assemble_unit with work_order_id: w01-suite-W03-training-R05 produced output:assemble_unit, consuming 1 call and 1 work unit. Pre-call available_outputs included output:activate_joint, output:form_core, output:shape_joint, output:treat_core. Post-call available_outputs added output:assemble_unit. Processing status: processing_completed. No prerequisites failed; operation succeeded via tool activation.

## W03-008

calibrate_bench was executed with work_order_id: w01-suite-W03-training-R06, producing output:calibrate_bench. This action consumed 1 work unit and 1 remaining call, adding the calibrated fixture output to available_outputs while preserving other inventory. The operation completed without irreversible failure, aligning with the tool's defined output and resource cost parameters.

## W03-009

form_core was executed with work_order_id: w01-suite-W03-training-R02, adding output:form_core, consuming 1 call and 1 work unit. Pre-call inventory included output:treat_core, enabling successful processing. The operation_status is processing_completed with a process_score of 0.5 and reward 1. This action is prerequisite for product acceptance workflows requiring output:form_core.

## W03-010

package_unit executed successfully, adding output:package_unit. Consumed 1 call and 1 work unit. Pre-call inventory included treated_core, formed_core, calibrate_bench, and all listed processing outputs except package_unit. Post-call inventory adds package_unit, reducing remaining_calls to 27 and work_units to 19. Feedback indicates processing completion with process_score 0.83 and reward 1. Hypothesis: Availability of required outputs (treated_core, formed_core, calibrate_bench) and sufficient work_units (20→19) enabled successful packaging, aligning with the observed processing_completed status.

## W03-011

The action 'shape_joint' was executed across multiple work orders, adding 'output:shape_joint' to available_outputs while consuming 1 call and 1 work unit. This operation succeeded when 'output:activate_joint' was present in starting_stock, as evidenced by consistent pre-call inventory across cases (R04, R05, R08, etc.). The immediate effect reliably produced 'output:shape_joint' without prerequisite failures, assuming the required input was already available. Hypothesis: 'shape_joint' completes successfully if 'output:activate_joint' exists pre-call, as all observed cases with this stock completed processing without failure.

## W03-012

treat_core was executed on work_order_id 'w01-suite-W03-training-R01', producing 'output:treat_core'. This action consumed 1 work unit and 1 remaining call, adding the treated core output to available_outputs while preserving prior inventory. The operation_status is processing_completed with no irreversible failure, confirmed by state_diff showing 'output:treat_core' added and resource deltas applied.

## W03-013

The 'tune_unit' action was executed, producing the 'output:tune_unit' and consuming 1 call and 1 work unit. This action successfully added 'output:tune_unit' to available_outputs, with no prior outputs removed. The operation status is 'processing_completed', and the work_order_ended remains false.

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
Hypothesis: The deliver action failed due to unmet delivery criteria despite having all required outputs, suggesting missing prerequisites or acceptance rules not satisfied.

## W03-017

The finish_work_order action was executed for work_order_id 'w01-suite-W03-training-R18' and 'w01-suite-W03-training-R19', resulting in 'publication_rejected' status. Pre-submission inventory included calibrated fixture output but lacked required processing outputs like 'shape_joint' (missing in R18) and other critical steps. The hypothesis is that incomplete processing (missing 'shape_joint' in R18, partial outputs in R19) failed to meet acceptance criteria, as evidenced by the rejected status and feedback indicating unfulfilled requirements.
