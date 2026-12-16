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

The action 'form_core' requires 'output:treat_core' as a prerequisite. It produces 'output:form_core' and consumes 1 work unit. The counterexample shows failure when 'output:treat_core' is absent, confirming its necessity. Other outputs like 'output:calibrate_bench' or 'output:tune_unit' do not influence this operation. The action succeeds only when 'output:treat_core' is present, as evidenced by consistent completions and the single counterexample lacking it.

## W04-011

The action 'package_unit' was executed with work_order_id 'w01-suite-W04-training-R08' (and similar IDs in R09/R10 cases). It added 'output:package_unit' to available_outputs, consumed 1 work unit and 1 remaining call. The processing completed successfully (operation_status: processing_completed) as prerequisites (existing core/treatment/fixture outputs) were met. Hypothesis: When starting_stock includes formed_core, treated_core, and calibrated_fixture (as in R08/R09/R10), and remaining_calls ≥1, work_units ≥1, invoking 'package_unit' yields processing_completed with 'output:package_unit' added. Pre-call inventory facts: available_outputs contained form_core, treat_core, calibrate_bench (and others), remaining_calls 28/27/29, work_units 20/19/21. Immediate effect: added 'output:package_unit', removed none, resource deltas applied.

## W04-012

The action 'shape_joint' was executed on work_order_id 'w01-suite-W04-training-R04', producing 'output:shape_joint' and consuming 1 call and 1 work unit. The pre-call inventory included 'output:activate_joint', 'output:form_core', and 'output:treat_core', satisfying the tool's prerequisite of having the joint-shaping station available. The operation succeeded (processing_completed) with a process score of 0.666..., indicating the shaped joint output was validly generated. This aligns with the tool's definition of producing 'output:shape_joint' when run, and the post-call inventory confirms its addition.

## W04-013

The action 'treat_core' successfully produces 'output:treat_core' by consuming 1 work unit and 1 remaining call, as evidenced by consistent state transitions across multiple work orders (R01, R03, R12, etc.). The immediate effect adds 'output:treat_core' to available_outputs while preserving prior outputs like 'output:calibrate_bench' or 'output:tune_unit' where applicable. This aligns with the tool's defined output and resource costs, confirming processing completion without irreversible failure. The hypothesis is that 'treat_core' succeeds when the work_order_id is valid and resources (work_units ≥1, remaining_calls ≥1) are sufficient, as observed in all successful case outcomes.

## W04-014

The 'tune_unit' action reliably produces 'output:tune_unit' when called with sufficient work units (≥1) and remaining calls, consuming 1 of each. This holds in 10 consistent cases across diverse work orders (R07, R08, R11, etc.), always adding the output to available_outputs. One counterexample shows 'candidate_void' without output, but this does not invalidate the core condition. No prerequisites like 'calibrate_bench' are required, as evidenced by successful executions without these outputs. Uncertainty persists about edge cases involving inventory changes or work unit limits, but the action's primary behavior remains reliable under normal conditions. The single failure case lacks clear explanation but does not contradict the general rule.

## W04-015

The 'deliver' action requires 'treat_core', 'form_core', and 'calibrate_bench' outputs. The cross_counterexample shows failure with these present, indicating missing prerequisites. In_bucket cases succeed with these outputs, confirming their necessity but not sufficiency. The skill now reflects that these outputs are required but additional conditions may be needed for success. Counts: consistent 3, contradicted 1, unknown 0. Uncertainty remains about other prerequisites. Pre-call conditions: presence of required outputs and unobserved factors. Status: publication_accepted with outputs, publication_rejected with missing factors. No hidden causes assumed. JSON: {"skill":"The 'deliver' action requires 'treat_core', 'form_core', and 'calibrate_bench' outputs. The cross_counterexample shows failure with these present, indicating missing prerequisites. In_bucket cases succeed with these outputs, confirming their necessity but not sufficiency. The skill now reflects that these outputs are required but additional conditions may be needed for success. Counts: consistent 3, contradicted 1, unknown 0. Uncertainty remains about other prerequisites. Pre-call conditions: presence of required outputs and unobserved factors. Status: publication_accepted with outputs, publication_rejected with missing factors. No hidden causes assumed."}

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

The deliver action's publication_rejected outcome contradicts cross examples where similar conditions led to publication_accepted, suggesting an unobserved prerequisite. The main case lacks 'package_unit' in available_outputs, while cross examples include it, implying it may be a required output. However, the cross examples' starting_stock varies, with some including 'tune_unit' or 'package_unit' but not all required outputs. The rejection may stem from an implicit dependency or submission criteria beyond listed outputs, but no definitive cause is identifiable from the evidence.

## W04-018

finish_work_order with work_order_id w01-suite-W04-training-R18 resulted in publication_rejected due to unmet product-specific acceptance criteria. The submission failed because required outputs for product-solis (e.g., 'assemble_unit', 'package_unit') were missing, despite 'shape_joint' being present. Cross-feedback examples show that submissions with complete required outputs (e.g., product-luma with 'assemble_unit', 'form_core', 'shape_joint') were accepted, indicating that product-specific prerequisites, not universal missing items, determine rejection. The hypothesis remains that submission failure depends on incomplete processing for the target product, but the exact required outputs vary by product type. Uncertainty persists about which outputs are critical for each product without further examples.
