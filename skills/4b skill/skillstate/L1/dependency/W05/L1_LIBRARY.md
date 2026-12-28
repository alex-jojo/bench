# L1 Skill Library

## W05-001

assemble_unit failed due to missing prerequisites in two cases (R13 and R14). The required output 'output:assemble_unit' could not be produced because critical preconditions like 'treat_core' (R13) or 'calibrate_bench' (R14) were absent in the available_outputs. Both attempts consumed 1 work unit and 1 remaining call, resulting in 'candidate_void' status with no new outputs generated. The failure was confirmed by the 'missing_processing_prerequisite' terminal_cause, indicating that the assembly-station tool requires specific intermediate outputs (e.g., treated core or calibrated bench) that were not present in the pre-call inventory. A testable hypothesis: the absence of 'treat_core' in R13 and 'calibrate_bench' in R14 directly caused the tool to fail, as these are explicitly listed as required inputs in the starting_stock description for each case.

## W05-002

The action 'calibrate_bench' failed with 'candidate_void' status due to a missing prerequisite. Pre-call inventory included 'output:activate_joint', 'output:shape_joint', and 'output:treat_core', but the required 'output:calibrate_bench' was absent. The attempt consumed 1 work unit and 1 remaining call, ending the work order with 'work_order_ended': true. The failure was attributed to 'missing_processing_prerequisite', as the required output was not present in available_outputs. The tool's required output 'output:calibrate_bench' was not in the starting_stock or subsequent available_outputs, necessitating its explicit presence for success. Hypothesis: The absence of 'output:calibrate_bench' in available_outputs directly caused the failure, as no other output satisfies the tool's required input.

## W05-003

The 'form_core' action failed with 'candidate_void' due to missing prerequisites. The required output 'output:form_core' was not produced, as the core-forming station could not complete its task. The pre-call inventory included 'output:activate_joint' and 'output:shape_joint', but 'output:form_core' was absent. The action consumed 2 work units and reduced remaining calls by 1, leading to a scrapped work order. The failure was attributed to 'missing_processing_prerequisite', indicating that the core-forming station lacked necessary inputs (e.g., untreated core or uncalibrated fixture). A hypothesis: the core-treatment ('treat_core') or calibration ('calibrate_bench') steps were not completed before attempting 'form_core', preventing the required output from being generated.

## W05-004

The action 'package_unit' with work_order_id 'w01-suite-W05-training-R18' failed due to a missing prerequisite, resulting in 'candidate_void' status. Pre-call inventory included 'output:treat_core' but lacked 'form_core' and other required outputs. The operation consumed 1 work unit and 1 remaining call, ending the work order. Immediate effect: 'candidate_voided' marked true, 'work_order_ended' true, and 'available_outputs' retained all listed items. The failure indicates missing processing steps (e.g., 'form_core') before packaging, despite 'treat_core' being present. Hypothesis: 'form_core' or other unconfirmed outputs were unprocessed, preventing packaging completion.

## W05-005

shape_joint failed due to missing prerequisites, despite treated core availability. The action required 'output:shape_joint' but failed with 'candidate_void' status, indicating unmet processing dependencies. Pre-call available_outputs included 'calibrate_bench', 'form_core', and 'treat_core', but the required sequence (e.g., calibration or forming) was uncompleted. This voided the operation, reducing work_units by 1 and remaining_calls by 1, with no output added. The failure aligns with 'missing_processing_prerequisite' feedback, suggesting indirect dependencies (e.g., calibration) were unfulfilled despite the treated core being present in starting_stock. Hypothesis: The shape_joint tool requires prior calibration or forming steps, which were not completed, preventing the operation from proceeding.

## W05-006

The tune_unit action failed in both cases (R16 and R17) due to missing prerequisites, resulting in 'candidate_void' status. In R16, available outputs included 'form_core' and 'treat_core', but the required processing steps (e.g., 'form_core' and 'treat_core') were not fully completed, leading to a failure. In R17, 'form_core' and 'treat_core' were present, yet the action still failed, indicating a missing dependency. The terminal cause was 'missing_processing_prerequisite', with resource costs of 4 and 5 work units respectively. The required output 'output:tune_unit' could not be produced due to unmet processing requirements, despite some intermediate outputs being available. A hypothesis is that 'form_core' and 'treat_core' must be fully processed before 'tune_unit' can succeed.

## W05-007

The action 'activate_joint' was executed with work_order_id 'w01-suite-W05-training-R03', producing 'output:activate_joint' and consuming 1 work unit and 1 remaining call. This operation succeeded in all 6 cases, adding the output to available_outputs while decrementing work_units and remaining_calls. The immediate effect confirmed processing_completed status, with no failures or missing prerequisites. The action's success relied on starting_stock absence of prior processing and available resources, aligning with public rules. The output 'output:activate_joint' is now present, enabling subsequent steps requiring this output as a prerequisite.

## W05-008

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W05-training-R05' (among others), producing 'output:assemble_unit' by adding it to available_outputs. This consumed 1 work unit and reduced remaining_calls by 1, with no removed outputs. The operation status was 'processing_completed' across all cases, confirmed by state_diff records showing 'output:assemble_unit' added and work_units decremented. A testable hypothesis: the presence of 'activated joint' in starting_stock (pre-call) enables assembly, while resource depletion (work_units) directly correlates with successful processing, as missing inputs or depleted resources would have failed the operation.

## W05-009

The calibrate_bench action was executed across multiple work orders (W05-009, W01-suite-W05-training-R06-R20), adding output:calibrate_bench to available_outputs in each case. This operation consumed 1 work unit and 1 remaining call per execution, with a consistent processing_completed status. The action's immediate effect was the addition of the calibrated fixture output, while varying required_outputs (e.g., product-vela, output:tune_unit, delivered) and submission tools (deliver, finish_work_order) were associated with different work orders. No failures occurred, but case R12 showed a 0.0 process score despite successful processing. The calibration output was critical for 10 distinct work orders, each with unique starting_stock and target requirements.

## W05-010

The 'form_core' action produces 'output:form_core' by consuming 1 work unit and 1 remaining call. It requires the presence of 'treated core' from starting stock to succeed. In 10 cases, it added 'output:form_core' and reduced work_units by 1, with varying process scores (0.0-0.5) but consistent processing completion. A hypothesis: if 'treated core' is present and no prior 'form_core' has been performed, the action will succeed, but repeated operations or missing inputs (e.g., 'treated core' absence) may fail. The immediate effect includes 'output:form_core' addition and resource depletion, with no reported failures in the observed cases.

## W05-011

The package_unit action was executed in three distinct work orders (W05-011, W05-012, W05-013), adding output:package_unit to available_outputs while consuming one call and one work unit. Prerequisites included pre-existing outputs like activated_joint, treated_core, and formed_core (varied by case), but no direct dependency on other outputs was enforced. The action succeeded in all cases, with no failures or resource depletion, and the submission tool 'deliver' remains untriggered as the deliverable (required_output: delivered) has not yet been accepted. The immediate effect was the addition of package_unit, with remaining calls and work units reduced by one in each case.

## W05-012

The action 'shape_joint' with work_order_id 'w01-suite-W05-training-R04' produced 'output:shape_joint', adding it to available_outputs. This consumed 1 work_unit and 1 remaining_call, leaving 23 work_units and 30 remaining_calls. The operation status was 'processing_completed', confirming the shaped joint output was successfully generated. Pre-call inventory included 'output:activate_joint', and the action's success relied on its availability. The output 'output:shape_joint' is now part of the available_outputs, critical for subsequent processing steps requiring the shaped joint.

## W05-013

The 'treat_core' action successfully produces 'output:treat_core' in multiple work orders (R01, R05, R13, R15, R19, R20), adding the output to available_outputs and consuming 1 work unit while decrementing remaining_calls by 1. This processing is applied across distinct targets (treated core, assembly-station, product delivery) with pre-existing starting_stock conditions, confirming the output's availability in each case. The action's success is evidenced by 'processing_completed' status and added outputs, with no resource depletion or failure in the observed cases. The immediate effect includes 'output:treat_core' in available_outputs, reduced work_units (from 24 to 23 in R01, 24 to 23 in R05, etc.), and remaining_calls (from 32 to 31 in R01, 32 to 31 in R05, etc.).

## W05-014

The action 'tune_unit' was executed with work_order_id 'w01-suite-W05-training-R07', producing 'output:tune_unit' and consuming 1 work_unit and 1 remaining_call. This added 'output:tune_unit' to available_outputs, enabling submission via 'finish_work_order' which resulted in 'publication_accepted'. The prerequisite 'activated joint' was present in starting_stock, and the required_output 'output:tune_unit' was fulfilled. A hypothesis is that the presence of 'activated joint' and sufficient work_units (pre-call: 21 → post-call: 20) allows successful processing and submission, with no missing inputs or resources.

## W05-015

The 'deliver' action was executed for three distinct work orders (W05-015, W05-016, W05-017) with work_order_ids 'w01-suite-W05-training-R08', 'w01-suite-W05-training-R09', and 'w01-suite-W05-training-R10'. Each submission resulted in 'publication_accepted', confirming the product met delivery requirements. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:treat_core', and others, with starting_stock varying slightly (e.g., 'activated joint' or 'treated core' present). Resource changes: remaining_calls decreased by 1 (from 32→26), work_units decreased by 1 (from 24→17), and work_order_ended was set to true. No prerequisites were missing, as all required outputs were present in available_outputs before submission. The action succeeded without failure or resource depletion.

## W05-016

finish_work_order with work_order_id w01-suite-W05-training-R06 resulted in publication_accepted. Pre-call available_outputs included output:calibrate_bench, output:form_core, and output:treat_core. The action consumed 2 work_units and reduced remaining_calls from 29 to 28. The required_output 'product-vela' was accepted despite incomplete processing (e.g., assemble_unit, package_unit not in available_outputs), suggesting acceptance criteria prioritized the treated_core presence over full assembly. Hypothesis: The system accepted the product based on the treated_core from starting_stock, aligning with the 'required_output' definition in the task context.

## W05-017

The deliver action for work order W05-017 was attempted but rejected due to publication_rejected. Pre-call available_outputs included activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, treat_core, and tune_unit. The failure likely stems from incomplete processing steps (e.g., missing assembly or calibration) despite present joint outputs. Resource costs: 5 work_units spent, 26 remaining calls. Hypothesis: Missing required processing (e.g., assemble_unit) or unmet acceptance criteria (e.g., incomplete product qualification) caused rejection, as the product lacked final validation steps.

## W05-018

finish_work_order failed with publication_rejected for work_order_id w01-suite-W05-training-R19. Pre-call available_outputs included activate_joint, assemble_unit, form_core, shape_joint, treat_core. The action consumed 1 remaining_call (from 28 to 27) and ended the work_order_ended state. Feedback showed a process_score of 0.5 with terminal_cause publication_rejected, indicating acceptance failure despite completed processing. The required_output product-vela was not met, though activate_joint was already present in starting_stock. This suggests missing intermediate processing steps (assemble_unit, form_core, etc.) or unmet acceptance criteria beyond the stated target.
