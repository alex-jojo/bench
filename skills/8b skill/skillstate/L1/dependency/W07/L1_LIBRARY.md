# L1 Skill Library

## W07-001

assemble_unit failed due to missing prerequisites in both cases. In R13, available_outputs lacked 'output:form_core' and 'output:shape_joint' (only 'output:shape_joint' was present), while R14 had 'output:form_core' but not 'output:shape_joint'. Both cases resulted in 'candidate_void' status with 'missing_processing_prerequisite' as the terminal cause. The action's required_output 'output:assemble_unit' was never produced, and work_order_ended was triggered prematurely.

## W07-002

calibrate_bench failed due to missing prerequisite

Action: calibrate_bench
Arguments: {
  "work_order_id": "w01-suite-W07-training-R15"
}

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
  }
}

Hypothesis: The action failed because the required output "output:calibrate_bench" was not present in the pre-call inventory (available_outputs contained only activate_joint, form_core, shape_joint, treat_core), violating the tool's prerequisite. This aligns with the terminal_cause "missing_processing_prerequisite" and the absence of the calibrated fixture output in the final state.

## W07-003

The action 'form_core' was attempted on work_order_id 'w01-suite-W07-training-R11' but failed with status 'candidate_void' due to missing prerequisites. Before the call, available_outputs included 'output:activate_joint' and 'output:shape_joint', but the required 'output:form_core' was absent. The failure indicates a missing_processing_prerequisite, as the tool's required input (likely dependent on prior steps like 'shape_joint' or 'activate_joint') was not fully satisfied. This resulted in work_order_ended: true, candidate_voided: true, work_units: 22, and remaining_calls: 28. The hypothesis is that the form_core operation could not proceed without the necessary intermediate outputs or completed processing steps.

## W07-004

The action 'package_unit' was attempted with work_order_id 'w01-suite-W07-training-R17' and 'w01-suite-W07-training-R18', resulting in 'candidate_void' status due to missing prerequisites. Pre-call inventory lacked 'output:tune_unit' (R17) and 'output:calibrate_bench' (R18), which are required for successful processing. The operation failed irreversibly, consuming 5 and 6 work units respectively, with no submission completed. The recorded cause was 'missing_processing_prerequisite', indicating necessary outputs were absent before the call.

## W07-005

The action 'shape_joint' was executed with work_order_id 'w01-suite-W07-training-R12', resulting in a 'candidate_void' status. Pre-call inventory included 'output:form_core' and 'output:treat_core', but 'output:shape_joint' (the required output) was absent. The failure stemmed from a missing prerequisite ('output:shape_joint' not present), leading to irreversible failure. Resource costs: work_units decreased by 1 (to 22), remaining_calls decreased by 1 (to 28), and the work_order_ended flag was set to true. No outputs were added, and 'output:shape_joint' remained unproduced.

## W07-006

tune_unit with work_order_id w01-suite-W07-training-R16 resulted in candidate_void status. The action failed due to missing_processing_prerequisite, as the required output 'output:tune_unit' was not produced. Pre-call available_outputs included 'output:activate_joint', 'output:form_core', 'output:shape_joint', and 'output:treat_core', but the tuning-station output was absent. This triggered irreversible_failure with 4 work_units spent and 1 remaining_call. The operation_status remains 'candidate_void' with no outputs added or removed. Hypothesis: The failure stems from the absence of the required tuning-station output in pre-call inventory, despite the treated core being present.

## W07-007

activate_joint with work_order_id: w01-suite-W07-training-R03

Immediate effect: processing_completed. Added output:output:activate_joint. Consumed 1 call and 1 work unit. Pre-call inventory: available_outputs:[] → post-call: available_outputs:[output:activate_joint]. No failures. Hypothesis: The action succeeded due to valid starting_stock and tool availability, producing the required output without prerequisites missing.

## W07-008

The action 'assemble_unit' was executed on work_order_id 'w01-suite-W07-training-R05', adding 'output:assemble_unit' to available_outputs. This consumed 1 remaining_call and 1 work_unit, reducing them to 27 and 19 respectively. The operation succeeded (processing_completed) with a process_score of 0.833, indicating the assembly-station output was successfully produced. Pre-call inventory included 'output:activate_joint', 'form_core', 'shape_joint', and 'treat_core', which satisfied the prerequisite for assembly. The hypothesis is that the presence of these outputs and sufficient resources (24 work_units initially) enabled the successful execution of the assemble_unit operation.

## W07-009

The action 'calibrate_bench' with argument bindings {"work_order_id":"w01-suite-W07-training-R06"} successfully produced 'output:calibrate_bench', adding it to available_outputs. This consumed 1 work unit and 1 remaining call. The operation status is 'processing_completed', confirmed by state_diff showing the output added and resource deltas. Pre-call inventory included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', and 'output:treat_core', with no missing prerequisites. The action's success is evidenced by the irreversible_failure flag as false and a process_score of 0.75.

## W07-010

The 'form_core' action reliably produces 'output:form_core' by consuming one call and one work unit, adding it to available_outputs while maintaining prerequisite inventory. This operation consistently achieves 'processing_completed' status across cases where 'output:treat_core' is present, with varying process scores but uniform resource deductions. The action's success depends on the presence of 'output:treat_core' in starting_stock, as evidenced by all successful executions occurring in contexts where this input was available.

## W07-011

package_unit was executed on work_order_id w01-suite-W07-training-R08, adding output:package_unit to available_outputs while consuming 1 work unit and 1 remaining call. The action succeeded in all three cases (R08-R10) despite varying starting_stock, indicating the packaging station's output is independent of the specific pre-existing processing outputs. The hypothesis is that the presence of the package_unit tool and sufficient work_units/remaining_calls enabled processing completion, as evidenced by the consistent addition of output:package_unit and resource deductions across identical action parameters.

## W07-012

shape_joint was executed on work_order_id 'w01-suite-W07-training-R04', producing 'output:shape_joint' with 1 work unit and 1 call consumed. Pre-call inventory included 'output:activate_joint', satisfying the prerequisite. The operation succeeded (processing_completed), adding 'output:shape_joint' to available_outputs while reducing remaining_calls to 30 and work_units to 23. Feedback indicated a process_score of 0.5 and reward of 1, confirming valid output generation without irreversible failure.

## W07-013

The action 'treat_core' was executed with work_order_id 'w01-suite-W07-training-R01', producing 'output:treat_core'. This consumed 1 work unit and 1 remaining call, adding 'output:treat_core' to available_outputs while preserving prior outputs like 'output:activate_joint' and 'output:shape_joint'. The operation completed successfully (processing_completed) with a process_score of 0.5 and reward 1, confirming the treated core output met requirements without voiding the candidate. Resource costs were 1 work unit, and no prerequisites were missing in this case.

## W07-014

tune_unit: Run the tuning station to produce its tuning-station output, adding 'output:tune_unit' to available_outputs while consuming 1 work unit and 1 remaining call.

## W07-015

Deliver the product for acceptance, confirming publication acceptance with no errors. The action 'deliver' was executed successfully, resulting in 'publication_accepted' status. The work_order_ended flag was set to true, remaining_calls decreased by 1, and work_units remained unchanged. The required outputs were present in available_outputs before submission, satisfying the deliverable criteria.

## W07-016

The action 'finish_work_order' with argument 'work_order_id' set to 'w01-suite-W07-training-R07' resulted in 'publication_accepted'. The pre-call inventory included available_outputs: ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], remaining_calls: 28, and work_order_ended: false. The immediate effect removed all available_outputs, decremented remaining_calls to 27, and set work_order_ended to true. Hypothesis: The submission succeeded due to the presence of all required outputs and correct tool usage, with no missing prerequisites or resource depletion detected prior to the call.

## W07-017

The deliver action was executed, resulting in publication_rejected due to incomplete required outputs. Pre-call available_outputs included activate_joint, form_core, shape_joint, treat_core, but missing assemble_unit and tune_unit, which are critical for product qualification. The submission failed despite partial completion, indicating a prerequisite shortfall before final delivery.

## W07-018

Interpret the submission rejection in W07-018: The finish_work_order action was executed with work_order_id 'w01-suite-W07-training-R19', resulting in 'publication_rejected'. Pre-submission inventory included ['output:activate_joint','output:assemble_unit','output:calibrate_bench','output:form_core','output:shape_joint','output:treat_core'], but required 'product-nova' output was absent. The rejection correlates with missing final assembly steps (e.g., package_unit/tune_unit) and incomplete processing chain, as evidenced by remaining_calls=26 and work_units=18 post-action. Hypothesis: The absence of 'product-nova' in available_outputs directly caused the rejection, despite partial processing completions.
