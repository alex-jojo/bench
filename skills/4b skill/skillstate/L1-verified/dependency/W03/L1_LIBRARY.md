# L1 Skill Library

## W03-001

Identify missing prerequisites for 'assemble_unit' action, which fails due to unmet processing dependencies. The action requires 'output:assemble_unit' but fails in both cases (R13/R14) with 'missing_processing_prerequisite' status, consuming 1 work unit and 1 call each. Pre-call available_outputs include 'treat_core' (R14) but not 'form_core' or 'calibrate_bench' (R13), indicating indirect dependencies. The failure in R14 (treat_core present) suggests missing intermediate steps like 'form_core' or 'calibrate_bench' as prerequisites. Hypothesis: 'assemble_unit' requires 'form_core' and 'calibrate_bench' in addition to 'treat_core' for successful completion.

## W03-002

The action 'form_core' with work_order_id 'w01-suite-W03-training-R11' failed as 'candidate_void' due to 'missing_processing_prerequisite'. The required output 'output:form_core' could not be produced because the prerequisite processing (e.g., 'activate_joint' or 'calibrate_bench') was not confirmed in available_outputs. Immediate effects: work_order_ended=True, work_units=20 (down from 21), remaining_calls=28 (down from 29). The failure indicates incomplete processing steps, with 'output:form_core' not added to available_outputs. The pre-call inventory included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', but no 'output:form_core' was generated. This suggests a missing dependency chain between 'form_core' and other required outputs.

## W03-003

The package_unit action failed in both cases (R16/R17) due to missing prerequisites, resulting in candidate_void. The required output 'output:package_unit' could not be produced because critical intermediate steps (e.g., form_core, assemble_unit, or treat_core) were not completed, despite available outputs like treated_core and activated_joint. This failure consumed 1 call and 1 work_unit, with remaining_calls and work_units reduced by 1 each. The terminal cause was 'missing_processing_prerequisite', indicating unresolved dependencies in the workflow.

## W03-004

The action 'shape_joint' failed as 'candidate_void' due to the absence of 'output:shape_joint' in pre-call available_outputs, despite the tool's description not listing prerequisites. However, counterexamples show the action succeeded when 'form_core' and 'treat_core' (unlisted prerequisites) were present, contradicting the 'missing_prerequisite' terminal_cause. The failure likely stems from unmet dependencies not explicitly defined in the tool's description, but the exact missing input remains unresolved. The terminal_cause 'missing_processing_prerequisite' is unverified by inventory changes, as 'shape_joint' was added in successful cases. Uncertainty persists about direct dependencies, especially with conflicting evidence between starting_stock and available_outputs.

## W03-005

The action 'tune_unit' with argument 'work_order_id': 'w01-suite-W03-training-R15' failed as a 'candidate_void' due to a missing prerequisite. Before the call, available_outputs included 'output:treat_core' and others, but 'output:tune_unit' (required_output) was absent. The operation consumed 1 work unit and 1 remaining_call, leaving 19 work_units and 27 remaining_calls. The failure was confirmed by the 'terminal_cause': 'missing_processing_prerequisite', indicating incomplete pre-requisite processing (e.g., 'form_core' or 'treat_core' not fully completed). The work_order ended with 'candidate_voided': true and 'work_order_ended': true, with no outputs added or replaced.

## W03-006

The action 'activate_joint' is called with a work_order_id, producing 'output:activate_joint' and consuming 1 work unit and 1 remaining call. Immediate effect: 'output:activate_joint' is added to available_outputs, with operation_status 'processing_completed'. Prerequisites are met via valid work_order_id, as evidenced by all 10 cases showing successful processing without failure. Resource costs are consistent: work_units decrease by 1 (from 24 to 23) and remaining_calls decrease by 1 (from 32 to 31) across all executions. The hypothesis is that the activation is possible when the work_order_id is valid and the required output is needed, as confirmed by the 10 cases where the operation succeeded without missing inputs or resource depletion.

## W03-007

The 'assemble_unit' action successfully produces 'output:assemble_unit', adding it to available_outputs while consuming one work_unit and one remaining_call. This operation is confirmed as processing_completed across all cases, with the output consistently appearing in available_outputs after the call. Resource counts decrease by 1 for work_units and remaining_calls, and feedback scores vary between 0.5 and 0.83, reflecting successful processing without failure. The action's immediate effect is the addition of 'output:assemble_unit' to the workpiece, with no removed outputs. Prerequisites are met through the presence of required inputs in starting_stock, and no repeated operations or resource depletion issues are recorded in the pre-call state.

## W03-008

Calibrate bench to produce calibrated fixture output, adding output:calibrate_bench and consuming 1 work unit and 1 remaining call. The action succeeded with no prerequisites missing, as starting_stock indicated no prior processing. Immediate effect: output:calibrate_bench is added to available_outputs, work_units drop to 23, and remaining_calls decrease to 30. No failures or resource depletion observed. This aligns with case R06's protocol_receipt showing processing_completed status and correct_submission acceptance.

## W03-009

The action 'form_core' was executed in multiple cases (R02, R05, R09, R12, R14, R15, R16, R18, R19, R20), producing 'output:form_core' in each instance. This operation consumed one call and one work unit, adding 'output:form_core' to available_outputs while retaining 'output:treat_core' from starting_stock. Success was recorded in all cases, with process scores ranging from 0.0 to 0.66. The immediate effect was the addition of 'output:form_core' to available_outputs, with no removals. The prerequisite 'output:treat_core' was present in starting_stock for all cases, enabling the core-forming process. A testable hypothesis: the presence of 'output:treat_core' in starting_stock is necessary for 'form_core' to succeed, as evidenced by the consistent addition of 'output:form_core' across all cases where 'output:treat_core' was available.

## W03-010

The action 'package_unit' was executed with the work_order_id 'w01-suite-W03-training-R08', adding output:package_unit to available_outputs. This consumed 1 work unit and 1 remaining call, reducing work_units from 20 to 19 and remaining_calls from 28 to 27. The pre-call state included treated core, formed core, and calibrated fixture outputs from starting_stock, while package_unit was newly added. The processing succeeded (operation_status: processing_completed) with no failures, as all required inputs were present. The immediate effect confirms output:package_unit is now available, and the work_order remains active. A testable hypothesis: if starting_stock includes treated core, formed core, and calibrated fixture, and work_units ≥1, then package_unit processing succeeds.

## W03-011

shape_joint is used to produce output:shape_joint, consuming 1 work unit and 1 remaining call. The action is triggered by valid work_order_id in cases where starting_stock includes 'The activated joint output is already present' or similar, adding output:shape_joint to available_outputs. Immediate effect: output:shape_joint is added, work_units decrease by 1, remaining_calls decrease by 1. Prerequisites are met when 'output:activate_joint' is present in available_outputs. Hypothesis: if 'output:activate_joint' is in available_outputs and work_units ≥1, shape_joint succeeds; otherwise, it fails due to missing inputs or resource depletion.

## W03-012

The 'treat_core' action successfully produces 'output:treat_core' in all 8 cases, adding it to available_outputs and consuming 1 work_unit and 1 remaining_call each time. The operation status is consistently 'processing_completed', with varying process_scores (0.0-0.5) but no failures. Key prerequisites include the work_order_id and starting_stock conditions, while the output is directly tied to the 'treat_core' tool's defined production. The action's success depends on the presence of required inputs and available resources, with no missing prerequisites identified in the pre-call inventory.

## W03-013

The action 'tune_unit' produces 'output:tune_unit' independently of starting_stock contents. Its submission success is not tied to 'calibrated_fixture' presence, as 3 cases lacked it (R11, R12, R13) yet achieved submission. 'Tune_unit' requires no inputs beyond the starting_stock, which may or may not include 'treated_core'. Uncertainty remains about unobserved cases, but the action's execution is independent of 'calibrated_fixture' status. Resource consumption (1 work_unit, 1 remaining_call) is consistent across all 10 cases, with submission outcomes varying independently of prerequisite inventory states. The presence of 'calibrated_fixture' in starting_stock is neither necessary nor sufficient for 'tune_unit' success. The skill's rules prioritize output generation over inventory dependencies for this action.

## W03-014

The 'deliver' action with work_order_id 'w01-suite-W03-training-R08' was executed, resulting in 'publication_accepted' for the target 'Produce and deliver one qualified product.' Pre-call available_outputs included all 8 listed outputs (activate_joint, assemble_unit, calibrate_bench, form_core, package_unit, shape_joint, treat_core, tune_unit), with 24 work_units and 32 remaining_calls. The action consumed 1 remaining_call and 5 work_units, leaving 19 work_units and 26 remaining_calls. No outputs were added/removed; the deliver submission tool successfully accepted the product, confirming the required_output 'delivered' was met via existing available_outputs. The hypothesis: pre-call availability of all 8 outputs and the 'deliver' submission tool enabled the acceptance, as evidenced by the 'publication_accepted' status and no irreversible failure.

## W03-015

The finish_work_order action was successfully executed for four cases (R04-R10), submitting product-solis and product-luma targets. In R04, the activated joint was pre-present, while R05-R10 required sequential processing (assemble_unit, form_core, treat_core, shape_joint) to meet acceptance rules. All submissions resulted in publication_accepted, with R05-R10 using 5-6 calls and 4-5 work units. Key outputs included activate_joint, shape_joint, and assembled components. The hypothesis is that pre-existing activated joints and completed processing steps (shape_joint in R04) satisfied acceptance criteria, while missing prerequisites in other cases were resolved by available outputs. Resource counts (work_units: 23-21, calls: 28-26) confirm successful completion without failures. However, counterexamples (R01, R02) show publication_rejected when calibrated_fixture was present, indicating that required outputs must align with product-specific acceptance rules. Missing inventory is unknown, but required outputs (e.g., shape_joint) are necessary for acceptance. Processing sequences and output completeness determine success, not just presence of any single output.

## W03-016

The 'deliver' action was attempted with the work_order_id 'w01-suite-W03-training-R20', but resulted in 'publication_rejected'. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit'. The required_output 'delivered' was not met, likely due to missing processing steps (e.g., 'assemble_unit', 'form_core', 'package_unit') required for qualification. The action consumed 1 remaining_call and 0 work_units, with 25 remaining_calls after failure. The hypothesis is that incomplete processing (e.g., missing 'package_unit') caused the rejection, as the product lacked final packaging.

## W03-017

The action `finish_work_order` with `work_order_id` "w01-suite-W03-training-R18" and "w01-suite-W03-training-R19" failed to meet publication requirements. Before submission, available_outputs included {"output:activate_joint", "output:calibrate_bench", "output:form_core", "output:treat_core", "output:tune_unit"} (R18) and {"output:activate_joint", "output:calibrate_bench", "output:form_core", "output:shape_joint", "output:treat_core", "output:tune_unit"} (R19). Both submissions were rejected due to incomplete processing of required outputs (product-solis and product-luma), with R18 lacking "output:shape_joint" and R19 missing "output:form_core". The failure stems from unmet acceptance criteria, not resource depletion or repeated operations, as evidenced by unchanged work_units and remaining_calls. The hypothesis is that missing intermediate processing steps (e.g., form_core or shape_joint) prevent qualification, requiring additional processing before submission.
