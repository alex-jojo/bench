# L1 Skill Library

## W08-001

The 'assemble_unit' action failed in both cases (R13 and R14) due to missing prerequisites. In R13, 'output:shape_joint' was absent, and in R14, 'output:form_core' was missing, preventing the required 'output:assemble_unit' from being produced. Both attempts consumed 3 and 2 work units respectively, with the work order ending after 'candidate_void' status. The failure stems from incomplete processing steps (e.g., missing 'shape_joint' or 'form_core') rather than resource depletion, as starting_stock only provided 'activated_joint' and 'treated_core' in R14. The required outputs for assembly are not present in available_outputs before the call, leading to rejection of the 'assemble_unit' operation.

## W08-002

The action 'calibrate_bench' failed with 'candidate_void' status due to a missing prerequisite. The required output 'output:calibrate_bench' could not be produced because no processing operation was performed on the supplied stock (starting_stock: 'No listed processing operation has been performed...'). This caused the operation to void, reducing work_units from 20 to 19 and setting candidate_voided to true. Available_outputs remained unchanged: ['output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core']. The failure was confirmed by the terminal_cause 'missing_processing_prerequisite', with 5 work_units spent and 4 correct steps completed before the error.

## W08-003

The action 'form_core' was attempted with work_order_id 'w01-suite-W08-training-R11', but failed due to a missing prerequisite (shape_joint not available). Before the call, available_outputs included 'output:activate_joint' and 'output:shape_joint' (though 'shape_joint' was not yet confirmed as present). The failure resulted in 'candidate_void' status, consuming 1 work_unit and ending the work_order. The required output 'output:form_core' was not achieved, with 'shape_joint' likely being a missing dependency. Hypothesis: 'shape_joint' must be completed prior to 'form_core' for success, but it was not available at the time of the call.

## W08-004

The action 'package_unit' was called with work_order_id 'w01-suite-W08-training-R17', but failed with status 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core'. The operation failed because required processing (e.g., core treatment or joint shaping) was not completed, despite the treated core and formed core being present. This resulted in a 1-work_unit cost, 1-remaining_call reduction, and a 'missing_processing_prerequisite' failure. The required output 'output:package_unit' was not produced, and the work_order_ended flag was set to true. The failure suggests unmet dependencies in the workflow, such as incomplete core treatment or joint activation, which are necessary for packaging.

## W08-005

The 'shape_joint' action was called with work_order_id 'w01-suite-W08-training-R12', but it failed with 'candidate_void' status due to a missing prerequisite. Before the call, available_outputs included 'output:form_core' and 'output:treat_core', but the required inputs for 'shape_joint' were not fully met. The terminal_cause indicates a missing_processing_prerequisite, suggesting an unmet dependency despite the presence of 'treat_core'. The action consumed 1 work unit and 1 remaining call, leading to a scrapped work_order with 'candidate_voided' set to true. The required output 'output:shape_joint' was not produced, and the work_order ended without submission.

## W08-006

The action 'treat_core' was called with work_order_id 'w01-suite-W08-training-R20', but failed as 'candidate_void' due to reprocessing an already completed operation. Pre-call available_outputs included 'output:form_core' and 'output:treat_core'; the tool's required output 'output:treat_core' was already present in starting_stock, making the call invalid. Resource costs: work_units decreased by 1 (from 23 to 22), remaining_calls decreased by 1 (from 29 to 28). The failure confirms that the treated core output was already supplied, violating the rule against reprocessing initially completed operations. Hypothesis: The pre-call inventory's 'starting_stock' explicitly states the treated core is already present, so the tool's required output is met without processing, leading to the invalid call.

## W08-007

The action 'tune_unit' was attempted with work_order_id 'w01-suite-W08-training-R16' but failed due to a missing processing prerequisite. The available_outputs before the call included 'output:form_core' and 'output:treat_core' (as per starting_stock), yet the operation status was marked as 'candidate_void'. The feedback indicates 'missing_processing_prerequisite' as the cause, though the required inputs (form_core and treat_core) were present. This suggests an unresolved dependency or unmet condition in the processing chain, despite the availability of core outputs. The action consumed 1 remaining_call and 1 work_unit, leaving 28 calls and 20 work_units. The failure highlights a gap in the required processing sequence, even with available resources.

## W08-008

The action 'activate_joint' with argument 'work_order_id' (e.g., 'w01-suite-W08-training-R03') produces 'output:activate_joint', adding it to available_outputs while decrementing remaining_calls and work_units by 1 each. This operation succeeds in all cases, confirming the output's creation and resource consumption. The immediate effect is 'processing_completed' with no failures, as evidenced by consistent state diffs and feedback scores across five distinct work orders. The prerequisite is the absence of prior processing on the supplied stock, validated by starting_stock data. The action's success depends on the work_order_id and available resources, with no indirect dependencies identified in the pre-call inventory.

## W08-009

assemble_unit was called in 10 distinct cases, adding output:assemble_unit to available_outputs and decrementing work_units by 1 each time. The operation status was consistently processing_completed across all cases, with work_units ranging from 24 to 20 pre-call and remaining_calls decreasing from 32 to 28. The testable hypothesis is that the presence of output:assemble_unit in available_outputs (confirmed in all 10 cases) and the required_output parameter (output:assemble_unit in 9 cases) predict successful processing, though the submission tool (finish_work_order vs deliver) varies by case.

## W08-010

The action 'calibrate_bench' with work_order_id 'w01-suite-W08-training-R06' added 'output:calibrate_bench' to available_outputs, consumed 1 work_unit and 1 remaining_call. This aligns with 8 cases where calibrating the bench produced the calibrated fixture output (output:calibrate_bench) when starting_stock included activated_joint, treated_core, and formed_core, and resources (work_units:24, release_candidates:1) were available. The hypothesis is that calibrating the bench succeeds when the required starting_stock components and resource counts are present, as evidenced by 8 successful processing_completed events across 8 distinct work orders with matching pre-call inventory states.

## W08-011

The action 'form_core' was executed in multiple cases, adding 'output:form_core' to available_outputs, consuming 1 call and 1 work unit. Success varied: in cases R02, R05, R14, R15, R18, R19, the operation succeeded (processing_completed, 0.5-1.0 process scores), while in R12, R20, it failed (0.0 scores). Prerequisites included pre-existing 'output:treat_core' in R02, R05, R08, R09, R14, R15, R18, R19, and 'output:activate_joint' in R08, R09, R14. Resource depletion reduced work_units from 24 to 23 in all cases. No submission tools were used here; acceptance depends on later steps. The immediate effect was consistent output addition, with no inventory removals.

## W08-012

The action 'package_unit' was executed for work_order_id 'w01-suite-W08-training-R08', adding 'output:package_unit' to available_outputs. This consumed 1 work_unit and 1 remaining_call, leaving 19 work_units and 27 remaining_calls. Pre-call inventory included 'output:activate_joint', 'output:shape_joint', 'output:treat_core', and 'output:assemble_unit' (from starting_stock). The operation succeeded, confirming that all required inputs (activated joint, shaped joint, treated core) were present in supplied stock, enabling the packaging process. A hypothesis: the presence of these pre-existing outputs in starting_stock allowed the packaging step to proceed without missing prerequisites, aligning with the required_output 'delivered'.

## W08-013

The 'shape_joint' action was executed across multiple work orders (W08-013, R04-R18), producing 'output:shape_joint' in all cases. Each invocation added the output to available_outputs, reduced work_units by 1, and decreased remaining_calls by 1. Success was recorded in 10/11 cases with processing_completed status, though 1 case (R11) had a 0.0 process_score. Key prerequisites included 'output:activate_joint' in pre-call states, with no missing inputs. The action's immediate effect consistently added 'output:shape_joint' and consumed 1 work unit. A testable hypothesis: if 'output:activate_joint' is present and work_units ≥1, 'shape_joint' will succeed, aligning with 11/11 successful executions in cases where starting_stock included activated joint.

## W08-014

The 'treat_core' action is successfully applied in six distinct work orders (R01, R05, R13, R15, R18, R19) to generate 'output:treat_core', consuming one work unit and one remaining call per invocation. The operation consistently completes with 'processing_completed' status, adding 'output:treat_core' to available_outputs while decrementing work_units and remaining_calls. Prerequisites include the presence of a valid work_order_id and the required_output 'output:treat_core' in each case. The tool's success is confirmed by the absence of failures, with no conflicting outputs or resource shortages in the pre-call state.

## W08-015

The action 'tune_unit' was executed for work orders W08-015 (R07-R19) with the argument 'work_order_id' derived from opening initial values. Each call added 'output:tune_unit' to available_outputs, consuming 1 work_unit and 1 remaining_call. Processing succeeded in all cases, with pre-call inventory including 'output:activate_joint', 'output:form_core', and 'output:treat_core' from starting_stock. The immediate effect confirmed 'processing_completed' for the tuning-station output, while 'output:tune_unit' became a new available_output. No prerequisites were missing, but resource depletion (work_units: 24→20, remaining_calls: 32→27) and shared outputs (e.g., 'output:shape_joint') indicated indirect dependencies. The hypothesis is that 'output:tune_unit' is a required intermediate for submission tools like 'deliver' or 'finish_work_order', pending acceptance validation.

## W08-016

The 'deliver' action was successfully executed for three distinct work orders (W08-016, W08-017, W08-018) with work_order_ids 'w01-suite-W08-training-R08', 'w01-suite-W08-training-R09', and 'w01-suite-W08-training-R10'. Each submission leveraged pre-existing outputs (activated_joint, treated_core, shaped_joint, form_core) from starting_stock, resulting in 'publication_accepted' status. Immediate effects included work_order_ended=True, work_units_spent=5/6/4, and remaining_calls=26/25/27. No new processing was required as all required outputs were already present in available_outputs.

## W08-017

The action 'finish_work_order' with work_order_id 'w01-suite-W08-training-R07' successfully submitted the product-nova target, resulting in 'publication_accepted'. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit', all of which were present in the starting_stock. The submission consumed 4 work_units and ended the work_order_ended state. The success relied on the pre-existing 'treated_core', 'formed_core', and 'activated_joint' outputs, which met the required_output 'product-nova' acceptance criteria. The hypothesis is that the presence of these core components and the correct submission tool enabled the acceptance.

## W08-018

The 'deliver' action with work_order_id 'w01-suite-W08-training-R19' failed, resulting in 'publication_rejected'. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit', but the required_output 'delivered' was unmet. Resource costs: 5 work_units spent, 24→19. The submission tool 'deliver' was used but failed due to missing final assembly (assemble_unit) and packaging (package_unit) outputs, which are critical for qualification. The rejection confirms incomplete processing of required steps, leaving the product unqualified for delivery.

## W08-019

The action 'finish_work_order' with work_order_id 'w01-suite-W08-training-R18' was attempted, but the submission for 'product-nova' was rejected. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core'. The required_output 'product-nova' was not fully met, leading to 'publication_rejected' status. No outputs were added/removed; resources remained at 19 work_units and 26 remaining_calls. The failure likely stems from unmet processing dependencies, as 'product-nova' acceptance rules require all outputs in its acceptance rule, which were not completed.
