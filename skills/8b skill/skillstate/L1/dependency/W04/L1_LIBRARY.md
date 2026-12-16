# L1 Skill Library

## W04-001

activate_joint failed due to missing prerequisite processing

Action: activate_joint
Arguments: {"work_order_id":"w01-suite-W04-training-R12"}
Immediate Effect: operation_status: candidate_void; outputs removed: ["output:calibrate_bench","output:treat_core","output:tune_unit"]; remaining_calls: 28; work_units: 21; feedback: terminal_cause: missing_processing_prerequisite

Hypothesis: The activation failed because the required input for activate_joint (presumably the shaped joint or calibrated fixture) was not present in available_outputs. Pre-call inventory showed output:calibrate_bench, output:treat_core, output:tune_unit, but not output:shape_joint or output:calibrate_bench (which might be required). The candidate_void status confirms the operation could not proceed due to unmet prerequisites.

## W04-002

The action 'assemble_unit' was executed on work_order_id 'w01-suite-W04-training-R14', resulting in a 'candidate_void' status due to a missing processing prerequisite. The operation consumed 1 work unit and 1 remaining call, ending the work order with 'work_order_ended': true and 'candidate_voided': true. Pre-call available_outputs included ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:treat_core', 'output:tune_unit'], but none satisfied the required input for 'assemble_unit'. The failure indicates an unmet dependency, as evidenced by the 'terminal_cause': 'missing_processing_prerequisite' and the absence of 'output:assemble_unit' in post-action outputs.

## W04-003

The action 'form_core' was attempted but resulted in a 'candidate_void' status due to a missing processing prerequisite. The pre-call inventory included 'output:calibrate_bench' and 'output:tune_unit', but the required inputs for 'form_core' were incomplete, leading to the work order being scrapped. The immediate effect is the voided candidate status with a 'missing_processing_prerequisite' terminal cause.

## W04-004

package_unit was attempted on work_order_id w01-suite-W04-training-R16/R17, resulting in candidate_void status. The action consumed 1 call and 1 work unit, reducing remaining_calls to 28/27 and work_units to 20/19. Available_outputs before the call included output:activate_joint, form_core, treat_core, and others, but missing prerequisites (likely assemble_unit or tune_unit) caused irreversible failure. The operation_status indicates a processing failure due to unmet dependencies, with no outputs added and the work_order marked as ended.

## W04-005

shape_joint failed due to missing prerequisite in W04-005

Action: shape_joint
Arguments: {"work_order_id":"w01-suite-W04-training-R13"}
Effect: {"observations":{"kind":"observations","value":{"operation_status":"candidate_void"}},"state":{"changes":[{"op":"delta","path":"/remaining_calls","value":-1},{"op":"delta","path":"/work_units","value":-1},{"op":"changed","path":"/work_order_ended","before":false,"after":true},{"op":"changed","path":"/candidate_voided","before":false,"after":true}],"compared":true,"kind":"state_diff","missing":[]}}
Immediate Effect: {"operation_status":"candidate_void","reason":"missing_processing_prerequisite","inventory_before":{"available_outputs":["output:calibrate_bench","output:form_core","output:treat_core","output:tune_unit"],"work_units":20,"remaining_calls":28},"inventory_after":{"available_outputs":[],"work_units":19,"remaining_calls":27}}

## W04-006

tune_unit action failed due to missing prerequisite

Action: tune_unit
Arguments: {"work_order_id":"w01-suite-W04-training-R15"}
Immediate Effect: {
  "operation_status":"candidate_void",
  "state_diff": [
    {"path":"/candidate_voided","op":"changed","before":false,"after":true},
    {"path":"/remaining_calls","op":"changed","before":28,"after":27},
    {"path":"/work_order_ended","op":"changed","before":false,"after":true},
    {"path":"/work_units","op":"changed","before":20,"after":19}
  ],
  "resources": {
    "work_units_spent":5,
    "remaining_calls":27
  }
}

Hypothesis: The absence of required_output "output:tune_unit" in available_outputs (pre-call inventory: ["output:activate_joint","output:assemble_unit","output:form_core","output:shape_joint","output:treat_core"]), combined with the task's requirement to produce "output:tune_unit", directly caused the candidate_void status via missing_processing_prerequisite. The action's prerequisite was not fulfilled, leading to irreversible failure.

## W04-007

The action 'activate_joint' was executed with work_order_id 'w01-suite-W04-training-R03', producing 'output:activate_joint'. This consumed 1 call and 1 work unit, adding the activated joint output to available_outputs while reducing remaining_calls and work_units by 1. The operation_status is 'processing_completed', confirming successful activation without prerequisites or failures.

## W04-008

assemble_unit with work_order_id w01-suite-W04-training-R05 produced output:assemble_unit, consuming 1 work unit and 1 call. Available_outputs added 'output:assemble_unit', remaining_calls decreased to 27, work_units decreased to 19. Processing succeeded with process_score 0.8333 and reward 1. No outputs removed. Pre-call inventory included 'output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core'.

## W04-009

Calibrate bench to produce calibrated fixture output, consuming 1 work unit and 1 call. This action consistently adds 'output:calibrate_bench' to available_outputs across multiple work orders (R06, R09, R13, R14, R16, R17) while decrementing remaining_calls and work_units. The operation_status is always 'processing_completed' with no irreversible failures, indicating successful execution under shared resource conditions.

## W04-010

The action 'form_core' was executed, producing 'output:form_core' from the starting stock containing 'output:treat_core'. This consumed 1 work unit and 1 remaining call, transitioning available_outputs from ['output:treat_core'] to ['output:form_core', 'output:treat_core']. The operation_status is processing_completed, with no failures or missing prerequisites detected in the pre-call inventory.

## W04-011

The action 'package_unit' was executed with work_order_id 'w01-suite-W04-training-R08' (and similar IDs in R09/R10 cases). It added 'output:package_unit' to available_outputs, consumed 1 work unit and 1 remaining call. The processing completed successfully (operation_status: processing_completed) as prerequisites (existing core/treatment/fixture outputs) were met. Hypothesis: When starting_stock includes formed_core, treated_core, and calibrated_fixture (as in R08/R09/R10), and remaining_calls ≥1, work_units ≥1, invoking 'package_unit' yields processing_completed with 'output:package_unit' added. Pre-call inventory facts: available_outputs contained form_core, treat_core, calibrate_bench (and others), remaining_calls 28/27/29, work_units 20/19/21. Immediate effect: added 'output:package_unit', removed none, resource deltas applied.

## W04-012

The action 'shape_joint' was executed on work_order_id 'w01-suite-W04-training-R04', producing 'output:shape_joint' and consuming 1 call and 1 work unit. The pre-call inventory included 'output:activate_joint', 'output:form_core', and 'output:treat_core', satisfying the tool's prerequisite of having the joint-shaping station available. The operation succeeded (processing_completed) with a process score of 0.666..., indicating the shaped joint output was validly generated. This aligns with the tool's definition of producing 'output:shape_joint' when run, and the post-call inventory confirms its addition.

## W04-013

The action 'treat_core' successfully produces 'output:treat_core' by consuming 1 work unit and 1 remaining call, as evidenced by consistent state transitions across multiple work orders (R01, R03, R12, etc.). The immediate effect adds 'output:treat_core' to available_outputs while preserving prior outputs like 'output:calibrate_bench' or 'output:tune_unit' where applicable. This aligns with the tool's defined output and resource costs, confirming processing completion without irreversible failure. The hypothesis is that 'treat_core' succeeds when the work_order_id is valid and resources (work_units ≥1, remaining_calls ≥1) are sufficient, as observed in all successful case outcomes.

## W04-014

The 'tune_unit' action successfully produces 'output:tune_unit' by consuming one call and one work unit, adding the output to available_outputs. This operation is consistently applied across multiple work orders (R07, R08, R11, etc.) where 'calibrate_bench' is present in starting_stock, with no prerequisite failures recorded. The immediate effect is the addition of 'output:tune_unit' and resource deductions, as evidenced by state_diff snapshots and feedback scores ranging from 0.0 to 0.714.

## W04-015

The action 'deliver' with arguments {"work_order_id":"w01-suite-W04-training-R08"} resulted in an immediate effect of "publication_accepted". The operation status was confirmed as successful, with the work_order_ended flag set to true and remaining_calls reduced by 1. The available_outputs list was fully consumed, and the work_units remained unchanged at 19. This outcome aligns with the required deliverable 'delivered' and the submission_tool 'deliver', indicating all prerequisites were met prior to the call.

## W04-016

finish_work_order with work_order_id w01-suite-W04-training-R04

Action: finish_work_order
Arguments: {"work_order_id":"w01-suite-W04-training-R04"}
Immediate effect: publication_accepted

Pre-call inventory: available_outputs [output:activate_joint, output:form_core, output:shape_joint, output:treat_core]
Post-call inventory: available_outputs removed, work_order_ended: true, remaining_calls: 28

Operation status: publication_accepted
Resource cost: 1 call (remaining_calls: 29 → 28)

Hypothesis: The submission succeeded because required outputs (product-solis) were fulfilled via starting_stock (form_core, treat_core) and completed processing (activate_joint, shape_joint) before submission.

## W04-017

The deliver action was executed for work_order_id 'w01-suite-W04-training-R20', resulting in publication_rejected. The pre-call available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], but submission failed. The immediate effect shows operation_status: 'publication_rejected', work_order_ended: true, remaining_calls: 25, and work_units: 18. The rejection occurred despite all required outputs being present, indicating a possible missing prerequisite or acceptance rule violation not captured in the observed state.

## W04-018

finish_work_order with work_order_id w01-suite-W04-training-R18 resulted in publication_rejected. The action used the available_outputs ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:treat_core', 'output:tune_unit'], but missing prerequisites like 'output:shape_joint' (required for product-solis) and incomplete processing steps (e.g., missing 'assemble_unit' or 'package_unit') caused the rejection. The work_order_ended flag was set to true, remaining_calls decreased by 1, and work_units remained at 20. Hypothesis: The submission failed due to unmet acceptance criteria, including absent critical outputs and incomplete required processing for the target product-solis.
