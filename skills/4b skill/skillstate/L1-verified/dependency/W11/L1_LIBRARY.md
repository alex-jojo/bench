# L1 Skill Library

## W11-001

The claim that 'treat_core' is a necessary prerequisite for 'assemble_unit' is contradicted by counterexamples where 'treat_core' was present in available_outputs post-action. The failure of 'assemble_unit' may stem from another missing input, not 'treat_core'. The necessity of 'treat_core' remains uncertain due to conflicting evidence: while the original evidence shows its absence before the call, counterexamples demonstrate its presence after the call. This inconsistency suggests the failure's cause is unresolved without further data. The original hypothesis about 'treat_core' being missing is invalid under the counterexamples, leaving the dependency status of 'treat_core' as unknown. The action's failure likely reflects a different missing prerequisite, but this cannot be confirmed without additional observations.

## W11-002

The action 'calibrate_bench' was attempted but failed with a 'candidate_void' status due to a missing prerequisite. The required output 'output:calibrate_bench' depends on the 'treated_core' being processed through 'treat_core' (not yet performed, as per starting_stock), despite 'treated_core' being present in the initial stock. The calibration tool's prerequisite is unmet, leading to a failed operation. The available_outputs remained unchanged, and the work_order ended with a 'scrapped' status due to missing_processing_prerequisite.

## W11-003

The 'form_core' action failed with 'candidate_void' status due to a missing prerequisite: the required output 'output:form_core' was not present in pre-call available_outputs. The work_order_id 'w01-suite-W11-training-R11' attempted to use the core-forming station but lacked the necessary input (no 'output:form_core' in starting_stock or prior processing). This voided the operation, ending the work_order with 1 work_unit and 1 remaining_call spent. The failure aligns with the recorded 'missing_processing_prerequisite' cause, as the tool requires all inputs, and the core-forming station was not activated. Hypothesis: The absence of 'output:form_core' in available_outputs (pre-call) directly caused the void, as the tool's required output was unmet.

## W11-004

The action 'package_unit' was attempted on two work orders (W11-004/R16 and W11-004/R17) with work_order_id 'w01-suite-W11-training-R16' and 'w01-suite-W11-training-R17', respectively. Both failed with 'candidate_void' status due to missing prerequisites: R16 lacked 'output:form_core' (required for packaging), while R17 lacked 'output:assemble_unit' (required for packaging). Pre-call available_outputs included 'treat_core', 'activate_joint', 'shape_joint', and 'calibrate_bench' in R16, and 'treat_core', 'form_core', 'activate_joint', 'shape_joint', and 'calibrate_bench' in R17. The failure confirmed that 'output:package_unit' could not be produced without prior processing steps (e.g., 'form_core' or 'assemble_unit'), aligning with the 'missing_processing_prerequisite' terminal_cause. The immediate effect was scrapping the work order with 4 and 5 work_units spent, respectively, and no outputs added.

## W11-005

The action 'shape_joint' with work_order_id 'w01-suite-W11-training-R12' failed as 'candidate_void' due to missing prerequisites. Pre-call available_outputs included ['output:assemble_unit', 'output:form_core', 'output:treat_core'], but the required 'output:shape_joint' was unattainable. The attempt consumed 1 work_unit (from 22→21) and 1 remaining_call (from 29→28), ending the work_order_ended. The failure indicates a missing input or unmet dependency, as the 'shape_joint' tool requires prior processing steps not confirmed in the available_outputs. A hypothesis: the absence of 'output:treat_core' (needed for joint shaping) or unprocessed 'form_core' prevents the operation, despite its presence in pre-call inventory.

## W11-006

Handle redundant core-treatment operations when treated core is already present in starting stock. Skip treat_core if output exists in starting stock, regardless of prior processing.

## W11-007

The action 'tune_unit' with work_order_id 'w01-suite-W11-training-R15' failed as a 'candidate_void' due to a missing prerequisite. Pre-call inventory showed no prior processing operations on the supplied stock, and the required output 'output:tune_unit' was not present in available_outputs. The tool's required output was not met, leading to a failed attempt. Resources: 1 work unit spent. Available_outputs before the call included ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'], none of which satisfied the tuning-station's required output. The failure was confirmed by the terminal_cause 'missing_processing_prerequisite' with a process_score of 0.4.

## W11-008

The action 'activate_joint' was executed in six distinct work orders (W11-008-R03, R06, R14, R15, R17, R18), each producing the output 'output:activate_joint' by running the joint-activation station. This operation consumed 1 work unit and 1 remaining call per invocation, adding 'output:activate_joint' to available_outputs in all cases. The immediate effect was 'processing_completed' with no failures, confirming the output's creation and resource depletion. The action's success relied on the absence of prior processing on the supplied stock, as noted in starting_stock for each case. No subsequent submissions or acceptance were detailed in the evidence, but the output was present in available_outputs post-activation.

## W11-009

The action 'assemble_unit' with work_order_id 'w01-suite-W11-training-R05' successfully produced 'output:assemble_unit', adding it to available_outputs while consuming 1 work unit and 1 call. This operation was confirmed across 10 cases, with feedback scores ranging from 0.0 to 1.0, though only 2 cases (R05 and R12) explicitly recorded 'processing_completed' status. The immediate effect included the addition of 'output:assemble_unit' to available_outputs, with no removed outputs. A hypothesis is that the presence of required starting_stock (treated core) and valid work_order_id permits this operation, though missing inputs or resource depletion could cause failure as observed in case R12 (score 0.0).

## W11-010

The 'calibrate_bench' action reliably produces 'output:calibrate_bench' when executed, consuming 1 work unit and adding the output to available_outputs. This aligns with 10 consistent cases where calibration is required for fixture-based processing, even when starting_stock contains pre-existing outputs. The action always succeeds with a process_score of 0.75, confirming its necessity as a prerequisite for fixture-dependent steps. One case (in_bucket[9]) shows a null prediction but still completes processing, indicating uncertainty in prediction accuracy, not the action's necessity. The rule is supported by 11 examples with no counterexamples, though one case remains unverified. Resources (work_units, release_candidates) were sufficient in all instances, and the calibration output was added without removal. The calibration's role as a foundational step for fixture-based workflows is confirmed, with no evidence of exceptions or hidden dependencies beyond the stated prerequisites.

## W11-011

The 'form_core' action successfully produces 'output:form_core' when 'treated_core' is present in starting_stock and work_units ≥24. Success depends on pre-call availability of 'treated_core' (present in 7/11 cases) and sufficient work_units (24→23 in 11 cases). Failed attempts (R12, R14) occurred when 'treated_core' was absent or resources were depleted. Immediate effect: 'form_core' added to available_outputs, work_units reduced by 1, calls reduced by 1. Submissions require 'form_core' as a prerequisite for 3/11 work_orders. Testable hypothesis: 'form_core' succeeds only when 'treated_core' is present and work_units ≥24. (8 consistent, 2 contradicted, 1 unknown).

## W11-012

The action 'package_unit' successfully produces 'output:package_unit' by consuming one work unit and one remaining call, adding the output to available_outputs. This succeeds in all three cases (R08, R09, R10) despite varying starting_stock conditions, as the activated joint and treated core are present in each. The immediate effect confirms processing_completed with no failures, preserving the required outputs and resource counts. A hypothesis: the presence of the activated joint (required for joint-shaping) and treated core (required for core-treatment) enables packaging without missing prerequisites, aligning with the starting_stock constraints.

## W11-013

The action 'shape_joint' produces 'output:shape_joint' only if 'output:activate_joint' is present. In 10 cases, 'output:activate_joint' was available, leading to successful processing. One counterexample shows 'output:activate_joint' absent, resulting in 'candidate_void' status. The action consumes 1 work unit and 1 call, adding 'output:shape_joint' to available_outputs when prerequisites are met. Success depends on 'output:activate_joint' being available, which was confirmed in 10 cases but missing in 1 case, though no failure occurred in the latter due to voided status. Prerequisites are necessary but not always sufficient if other conditions (e.g., resource limits) apply. Output creation is tied to prerequisite presence, with no irreversible failures. Uncertainty remains about direct dependencies in cases where prerequisites are present but outcomes vary.

## W11-014

The 'treat_core' action produces 'output:treat_core' only when it is not already present in available_outputs. In one counterexample, attempting to re-run 'treat_core' on a workpiece where 'output:treat_core' was already supplied resulted in 'candidate_void' status, contradicting the hypothesis that it always produces 'processing_completed'. This confirms that 'treat_core' is a required intermediate output for workflows requiring it, but its application is conditional on the absence of the output in available_outputs. The action consumes 1 work_unit and adds 'output:treat_core' to available_outputs when executed on a workpiece without pre-existing 'output:treat_core'. The counterexample reveals that the original hypothesis of universal success was incorrect, as the action's validity depends on the initial state of the workpiece's inventory. The revised rule acknowledges that 'treat_core' is necessary for workflows requiring 'output:treat_core' but cannot be reapplied if the output is already present.

## W11-015

The action 'tune_unit' was executed across multiple work orders (W11-015, W11-016, etc.), adding 'output:tune_unit' to available outputs in each case. Each call consumed 1 work unit and 1 remaining call, with 'processing_completed' status. Prerequisites included the presence of 'output:activate_joint' in starting_stock and sufficient work units (24–22). The immediate effect was the addition of 'output:tune_unit' and resource depletion. A testable hypothesis: the presence of 'output:activate_joint' and available work units (≥22) enables 'tune_unit' to succeed, aligning with the observed 'processing_completed' status in all 8 cases.

## W11-016

The 'deliver' action was executed with work_order_id 'w01-suite-W11-training-R08', 'w01-suite-W11-training-R09', and 'w01-suite-W11-training-R10', resulting in 'publication_accepted' in all cases. Pre-call inventory included 'output:activate_joint', 'output:treat_core', and 'output:form_core' (varied by case), with 'available_outputs' containing all required processing outputs. Resource costs were 5, 6, and 7 work_units respectively, confirming successful delivery without prerequisites missing. The action leveraged existing outputs (e.g., 'treat_core' in R08/R09, 'activate_joint' in R10) and completed processing steps to meet the 'delivered' target.

## W11-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W11-training-R07', resulting in 'publication_accepted' for the target 'product-orion'. Immediate effects include the work_order_ended flag set to true, remaining_calls reduced by 1 (from 29 to 28), and no changes to available_outputs. The pre-call inventory included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit', which remained unchanged. The success status confirms all required outputs were met through prior processing, with no resource depletion or failures. The hypothesis is that the required 'product-orion' was completed via the sequence of activated joint, calibrated fixture, shaped joint, and tuned unit outputs, satisfying the acceptance criteria.

## W11-018

The deliver action for work_order_id 'w01-suite-W11-training-R19' failed with publication_rejected. Pre-call available_outputs included 'activate_joint', 'assemble_unit', 'calibrate_bench', 'form_core', 'shape_joint', 'treat_core', and 'tune_unit', but required outputs like 'form_core' and 'treat_core' were missing, preventing qualification. The deliver tool was called with the specified work_order_id, but the product failed acceptance, leaving all outputs unchanged. The failure is attributed to unmet acceptance criteria, not processing errors, as the required_output 'delivered' was not achieved.

## W11-019

The action 'finish_work_order' was called with work_order_id 'w01-suite-W11-training-R18', resulting in 'publication_rejected'. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core'. The required deliverable 'product-orion' failed acceptance because missing prerequisites (e.g., incomplete processing of 'assemble_unit' or 'form_core') were unmet, despite 'treat_core' being present. Resource costs: 5 work_units spent, 27 remaining calls. The submission tool 'finish_work_order' was used, but the target 'product-orion' lacked required outputs, leading to rejection. Hypothesis: incomplete processing of core and joint stages (e.g., missing 'assemble_unit' or 'form_core') directly caused the failure, as these are critical for product qualification. The counterexample confirms 'assemble_unit' and 'form_core' were absent post-action, validating their necessity. However, the initial claim's assertion that these steps were 'incomplete' is contradicted by the counterexample's evidence of their absence, leaving uncertainty about whether their absence was due to failure to process or deliberate omission. The revised rule emphasizes that missing prerequisites (e.g., 'assemble_unit', 'form_core') directly cause rejection, but the exact cause of their absence remains unresolved.
