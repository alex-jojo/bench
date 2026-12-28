# L1 Skill Library

## W06-001

The 'assemble_unit' action failed in both cases (R13 and R14) due to missing prerequisites. In R13, the required 'output:assemble_unit' could not be produced because 'form_core' and 'shape_joint' were absent, despite 'activate_joint' and 'shaped_joint' being available. In R14, 'form_core' was present but 'shape_joint' and 'treat_core' were missing, preventing completion. Both attempts resulted in 'candidate_void' status, ending the work order with 3 work_units spent and 1 remaining_call. The failure stems from unmet dependencies, not resource depletion, as required outputs like 'form_core' and 'shape_joint' were not confirmed in pre-call inventory. Hypothesis: Missing 'form_core' or 'shape_joint' in R13/R14 directly caused the prerequisite failure, as these are critical for assembly.

## W06-002

The action 'calibrate_bench' was called with work_order_id 'w01-suite-W06-training-R15', but failed as a 'candidate_void' due to missing prerequisites. Pre-call available_outputs included 'output:activate_joint', 'output:form_core', and 'output:treat_core'. The attempt consumed 1 work unit, reduced remaining_calls by 1, and set 'candidate_voided' to true, ending the work_order. The required output 'output:calibrate_bench' was not produced, leading to a 'scrapped' state with terminal_cause 'missing_processing_prerequisite'. The failure confirms that the calibrated fixture output was not generated, despite the tool's defined production.

## W06-003

form_core failed due to missing prerequisite: required output 'output:form_core' not produced, candidate_voided: true, work_units: 21 (pre:22), remaining_calls: 28 (pre:29). Immediate effect: operation_status 'candidate_void' (processing failed). Pre-call available_outputs: ['output:activate_joint', 'output:calibrate_bench', 'output:shape_joint']. Feedback: missing_processing_prerequisite (no output:form_core generated). Hypothesis: missing prerequisite 'form_core' inputs (e.g., untreated core or uncalibrated fixture) despite activated joint present in starting_stock.

## W06-004

The action 'package_unit' failed with 'candidate_void' due to a missing prerequisite: the 'treated_core' output was not present. Before the call, available_outputs included 'treat_core' (from starting_stock), but the 'treat_core' processing step was not completed. This left the 'package_unit' tool without the required input, leading to a failed operation. The pre-call inventory showed 24 work_units and 32 remaining_calls, which were reduced by 1 and 1, respectively, after the failed attempt. The hypothesis is that the missing 'treated_core' output (from 'treat_core' processing) is the unmet prerequisite for packaging.

## W06-005

The 'shape_joint' action failed due to a missing prerequisite, despite the 'treat_core' being present in available_outputs. The required output 'output:shape_joint' was not produced, as the tool's processing was invalidated by an unmet dependency. Pre-call inventory included 'form_core' and 'treat_core', but the shape_joint operation was marked as 'candidate_void' with a 'missing_processing_prerequisite' error. Work units and remaining calls were reduced, and the work_order_ended flag was set to true. The failure suggests an unresolvable dependency chain, though the 'treat_core' was confirmed available.

## W06-006

The 'tune_unit' action failed in both cases (R16/R17) due to missing prerequisites: the 'tune_unit' requires 'output:treat_core' and prior processing steps like 'activate_joint' or 'calibrate_bench' (present in R16 but not R17). The immediate effect was 'candidate_void' with work_order_ended=true, work_units=-1, and remaining_calls=-1. Available_outputs remained unchanged (R16: ['activate_joint', 'calibrate_bench', 'form_core', 'shape_joint', 'treat_core']; R17: ['activate_joint', 'assemble_unit', 'form_core', 'shape_joint', 'treat_core']). The failure was attributed to 'missing_processing_prerequisite', not resource depletion, as both cases had sufficient work_units (24) and release_candidates (1). The required_output 'output:tune_unit' was never produced, and the work_order ended without submission.

## W06-007

The action 'activate_joint' was successfully executed across five cases (R03, R15, R17, R18, R19), adding 'output:activate_joint' to available_outputs in each. Each call consumed 1 work_unit and reduced remaining_calls by 1, with no failures. The operation status was 'processing_completed' in all instances, confirming the output's creation. Pre-call inventory showed 24 work_units, which dropped to 22 after the final call. The required output 'output:activate_joint' was confirmed in all cases, with no missing prerequisites. The skill's hypothesis is that 'activate_joint' reliably produces the output when no prior processing is required, consuming 1 work_unit per call.

## W06-008

The 'assemble_unit' tool successfully generates 'output:assemble_unit' when the activated joint and other required starting materials are present in available_outputs. This action consumes one work unit and one remaining call, adding 'output:assemble_unit' to the available_outputs list. Success depends on the presence of prerequisite outputs (e.g., 'output:activate_joint') and sufficient resources. The action is repeated across multiple work orders (R05-R20) with consistent outcomes, though some cases lack full starting_stock details. Immediate effects include output addition and resource depletion, with no failures recorded in the evidence.

## W06-009

Calibrate_bench is a prerequisite for multiple work orders (R06-R20), adding output:calibrate_bench to available_outputs and consuming 1 work unit/remaining_call. Success depends on pre-existing outputs (e.g., output:activate_joint, output:shape_joint) and sufficient resources. Failed cases (R11, R13) show 0.0 process scores, but no explicit missing prerequisites are documented. Submissions (R07, R20) succeeded with publication_accepted, while others (R06, R10) failed due to incomplete processing. Immediate effect: output:calibrate_bench added, work_units/-1, remaining_calls/-1. Prerequisites include available outputs and resource counts, but no direct dependency on other tools is confirmed.

## W06-010

The 'form_core' action produces 'output:form_core' by consuming one work unit and one call, adding it to available_outputs. Success is observed in 10/12 cases, with 2 failures (R12, R15) due to missing prerequisites or zero process scores. Prerequisites include 'treated_core' in 7 cases, while 5 cases start with no prior processing. Immediate effect: 'output:form_core' is added, work_units decrease by 1, and remaining_calls decrease by 1. Failures occur when 'treated_core' is absent or process_score is zero, indicating missing inputs or invalid states. The action is critical for core-forming workflows requiring 'treated_core' in 7 cases, but may fail without it in 5 cases.

## W06-011

The action 'package_unit' was executed with the work_order_id from the opening, adding 'output:package_unit' to available_outputs. This processing consumed 1 remaining_call and 1 work_unit, resulting in 'processing_completed'. The pre-call inventory included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit'. The immediate effect confirms the addition of 'output:package_unit' and a decrement in work_units (from 20 to 19 in R08, 19 to 18 in R09, 18 to 17 in R10). The hypothesis is that the presence of all required outputs (including 'output:activate_joint' and 'output:treat_core') and sufficient work_units (≥24 initially) enables successful packaging, with no missing prerequisites in these cases.

## W06-012

The action 'shape_joint' was executed with work_order_id 'w01-suite-W06-training-R04', producing 'output:shape_joint' and consuming 1 work unit and 1 call. Pre-call available_outputs included 'output:activate_joint'; post-action, 'output:shape_joint' was added. The operation status was 'processing_completed' across all cases, confirmed by state_diff showing 'output:shape_joint' added and work_units decreased. Hypothesis: The presence of 'output:activate_joint' in pre-call inventory and correct arguments enabled the processing, aligning with the required output 'output:shape_joint' in the work_order's starting_stock.

## W06-013

The action 'treat_core' was executed with the argument 'work_order_id' set to 'w01-suite-W06-training-R01', producing 'output:treat_core'. This operation consumed 1 work unit and 1 remaining call, adding 'output:treat_core' to available_outputs. Pre-call inventory showed 24 work_units and 32 remaining_calls, which decreased to 23 and 31 post-operation. The immediate effect confirmed processing_completed, with no removals or conflicts. A hypothesis: if the work_order_id is valid and starting_stock permits, 'treat_core' will succeed, adding the output and reducing resources as observed.

## W06-014

The 'tune_unit' action successfully produced 'output:tune_unit' in all 5 cases, consuming 1 work unit and 1 remaining call each time. This output was added to available_outputs in every instance, with no failures reported. The success of this processing depends on pre-existing outputs like 'activated_joint' and 'treated_core' from starting_stock. While 'tune_unit' completed without issues, final delivery acceptance (required_output: 'delivered') remains unresolved in 4 cases, indicating additional processing steps (e.g., assembly or packaging) may be needed before submission. The hypothesis is that if all required outputs are present, the 'deliver' tool will accept the product, given the successful completion of tuning.

## W06-015

The 'deliver' action was executed successfully in three distinct cases (R08, R09, R10) with the same target of 'Produce and deliver one qualified product.' Each case required the presence of 'output:activate_joint', 'output:treat_core', and 'output:form_core' (varied starting_stock), and all available_outputs included the full set of tool outputs. The submission resulted in 'publication_accepted' with work_units_spent=5, and work_order_ended=true. The immediate effect was the end of the work order, with no missing prerequisites or resource depletion. The success relied on the pre-call availability of critical outputs and the correct use of the 'deliver' submission tool, confirmed by the 'processing_completed' status and 'publication_accepted' outcome.

## W06-016

The action 'finish_work_order' with argument 'work_order_id': 'w01-suite-W06-training-R06' was executed, resulting in 'publication_accepted'. Before the call, available_outputs included 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint'. The action ended the work order (work_order_ended: true) with 1 fewer remaining_call (from 29 to 28) and 22 work_units. The required_output 'product-vela' was successfully submitted, confirming no missing prerequisites as all needed outputs were present pre-call. No outputs were added/removed; the success relied on pre-existing 'activate_joint' and 'shape_joint' outputs meeting the target's acceptance criteria.

## W06-017

The deliver action was executed with work_order_id 'w01-suite-W06-training-R20', resulting in publication_rejected. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit', but required processing steps like 'form_core' and 'treat_core' were uncompleted, leaving the product unqualified. Resource costs: work_units dropped from 24 to 19. The rejection suggests missing prerequisites, though starting_stock provided 'output:shape_joint' and 'output:activate_joint'. Hypothesis: incomplete assembly or treatment steps (e.g., 'assemble_unit', 'treat_core') caused failure to meet delivery criteria.

## W06-018

finish_work_order called with work_order_id 'w01-suite-W06-training-R19' resulted in publication_rejected. Pre-call available_outputs included 'activate_joint', 'assemble_unit', 'form_core', 'shape_joint', 'treat_core' (treated_core present per starting_stock). Required_output 'product-vela' was not achieved, leading to rejection. State changes: remaining_calls decreased by 1 (from 28 to 27), work_order_ended set to true. Resources: work_units dropped from 24 to 20. Missing prerequisites: 'assemble_unit', 'form_core', 'shape_joint' (required for product-vela) were unprocessed, though 'treat_core' was present. Feedback: process_score 0.5 (partial completion), terminal_cause 'publication_rejected'.
