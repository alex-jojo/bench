# L1 Skill Library

## W12-001

The action 'assemble_unit' with work_order_id 'w01-suite-W12-training-R13' failed as 'candidate_void' due to a missing processing prerequisite. Pre-call inventory showed 'output:activate_joint' present but no other outputs met the required 'output:assemble_unit' dependency. The attempt consumed 1 work_unit and 1 remaining_call, leaving 'work_units' at 19 and 'remaining_calls' at 27. The failure confirms the absence of required intermediate steps (e.g., 'form_core' or 'treat_core') despite 'activate_joint' availability. A hypothesis: the missing prerequisite is the treated core ('output:treat_core') not being present in available_outputs before the call.

## W12-002

The action 'calibrate_bench' failed with status 'candidate_void' due to a missing prerequisite, despite the 'treated core' being present in starting_stock. The required output 'output:calibrate_bench' could not be produced, as the prerequisite processing (likely 'treat_core') was unconfirmed. The pre-call inventory showed 'treated core' present, but the action failed, indicating a missing input or dependency. The feedback attributes the failure to 'missing_processing_prerequisite', suggesting an unmet condition for the calibrate_bench tool's execution.

## W12-003

The action 'form_core' with work_order_id 'w01-suite-W12-training-R11' failed as a 'candidate_void' due to a missing prerequisite. Before the call, available_outputs included 'output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', and 'output:tune_unit'. The operation required 'output:form_core' but failed because no prior processing (e.g., 'activate_joint' or 'calibrate_bench') was completed, violating the required sequence. This caused the work_order_ended to be true, work_units to drop from 21→20, and remaining_calls to decrease from 29→28. The failure was confirmed by the terminal_cause 'missing_processing_prerequisite', with no new outputs added. A hypothesis: the missing 'output:form_core' dependency (e.g., unprocessed 'activate_joint') directly caused the void, as the starting_stock only provided 'activated_joint' without required pre-processing steps.

## W12-004

The 'package_unit' action requires all processed outputs (form_core, treat_core, shape_joint, activate_joint, tune_unit) to be present, not just starting_stock items. The skill's hypothesis conflates starting_stock with processed outputs, leading to incorrect failure attributions. Cross-feedback counterexamples show that missing processed outputs (e.g., form_core, tune_unit in R16) trigger failures, contradicting the skill's claim about starting_stock. The correct condition is that package_unit depends on completed processing steps, not pre-existing stock items. Missing any of these processed outputs invalidates the action, but the skill's assertion about starting_stock is untestable due to conflicting state data. The revised rule prioritizes processed outputs over starting_stock for package_unit success. Counts: 2 contradicted, 1 counterexample, 0 unknown. Uncertain dependencies include exact outputs required for package_unit, especially when multiple processing steps are involved.

## W12-005

The action 'shape_joint' with work_order_id 'w01-suite-W12-training-R12' failed as a 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included 'output:assemble_unit', 'output:form_core', and 'output:treat_core', but the required 'output:shape_joint' was not produced. The operation consumed 1 work_unit and reduced remaining_calls from 29 to 28. The failure indicates an unmet dependency, as the 'treated core' (from starting_stock) alone does not suffice for 'shape_joint' without prior processing steps like 'form_core' or 'treat_core' (though these were present in available_outputs). The work_order ended with 'candidate_voided': true, and no submission occurred.

## W12-006

The action 'tune_unit' failed with 'candidate_void' due to a missing prerequisite, as no prior processing steps (like activating joints or forming cores) were completed. The tool requires 'output:tune_unit' but the starting_stock indicates no prior processing, leading to a failed attempt. Resources were consumed (work_units: -1, remaining_calls: -1), and the work_order ended. Available_outputs remained unchanged, but the candidate_voided flag was set, indicating the operation could not proceed due to unmet dependencies.

## W12-007

The action 'activate_joint' successfully produced 'output:activate_joint' in multiple work orders (R03, R05, R06, R14, R15, R17, R19), each time consuming 1 work unit and 1 remaining call. The output was added to available_outputs, confirming the processing completed without failure. Pre-call inventory showed 24 work units and 32 remaining calls, which decreased to 23 and 31 respectively. No missing prerequisites were identified, as the activation tool's required input (no listed processing) was met by the starting_stock. The immediate effect was the addition of 'output:activate_joint' in all cases, with no conflicts or failures reported.

## W12-008

The 'assemble_unit' action was executed, producing 'output:assemble_unit' and reducing remaining_calls and work_units by 1 each. All 11 cases confirmed successful processing (operation_status: processing_completed), adding the output to available_outputs. Resource consumption was consistent across cases, with no failures reported. The action's success relied on pre-existing outputs like 'form_core' and 'treat_core' in most scenarios, though some cases lacked required inputs (e.g., 'shape_joint' in R12). The immediate effect was confirmed in all cases, with varying feedback scores but no operational failures.

## W12-009

The calibrate_bench tool was successfully executed across multiple work orders (R05-R20), adding output:calibrate_bench to available_outputs in each case. Resource costs were consistent: 1 work_unit and 1 remaining_call consumed per execution. Feedback scores varied (0.375-0.75), but all operations completed with processing_status:processing_completed. Key dependencies included pre-existing outputs like output:activate_joint and output:treat_core, while resource constraints (work_units:24→20) and submission tools (finish_work_order/deliver) varied by case. The calibrated fixture output became a shared candidate in 12 cases, though acceptance outcomes (publication_accepted/rejected) were unresolved in 11 cases.

## W12-010

The action 'form_core' was executed with work_order_id 'w01-suite-W12-training-R02', adding output:form_core to available_outputs while decrementing remaining_calls (31→30) and work_units (24→23). This processing succeeded in 10/11 cases, with 1 case (R12) showing 0.0 process_score. Prerequisites included 'output:treat_core' in all cases, and the action's success relied on available 'treat_core' and sufficient work_units. The hypothesis is that 'form_core' requires 'treat_core' and ≥24 work_units, with 24 units consumed per execution. Resource depletion and repeated operations (e.g., R02, R07) may cause failures if not tracked.

## W12-011

The action 'package_unit' was executed in three distinct work orders (W12-011, W12-012, W12-013) with varying starting stocks, each time adding 'output:package_unit' and reducing remaining_calls and work_units by 1. Prerequisites included the presence of 'activated_joint' and 'treated_core' (or 'formed_core' in one case), though starting_stock details varied. Immediate effects: added 'package_unit' output, consumed 1 call and 1 work unit. Submissions were not performed, as the required 'delivered' output was not yet achieved. Hypothesis: If 'activated_joint' and 'treated_core' are present and work_units ≥1, 'package_unit' will succeed, but delivery requires additional processing steps.

## W12-012

The action 'shape_joint' was executed across multiple work orders (W12-012, W12-018, etc.), each time producing 'output:shape_joint' and consuming 1 work unit and 1 remaining call. The operation succeeded in all cases, adding 'output:shape_joint' to available_outputs and reducing work_units by 1. Pre-call inventory included 'output:activate_joint' in all cases, which was a required input for the joint-shaping process. The hypothesis is that the presence of 'output:activate_joint' in starting_stock enables 'shape_joint' to complete successfully, as evidenced by consistent processing_completed status across 12 cases. No prerequisites beyond the activated joint were required, though the tool's description specifies it as the only output produced.

## W12-013

The action `treat_core` was executed across multiple work orders (R01, R07, R10, R13, R15, R18, R20), producing `output:treat_core` in each case. Each call added the output to `available_outputs`, reduced work units by 1, and decreased remaining calls by 1, with `operation_status` set to `processing_completed`. The required output `output:treat_core` was consistently fulfilled, with no failures or missing prerequisites. The tool’s success relied on pre-existing `work_order_id` and `starting_stock` conditions, but no prior outputs were required for this step. The final state included `output:treat_core` in all cases, with no conflicts or missing inventory.

## W12-014

The action 'tune_unit' requires 'activated_joint' in starting_stock and sufficient work_units (≥24) for execution, but its success depends on the absence of 'assemble_unit' in starting_stock. Hypothesis: 'activated_joint' and work_units are necessary, while 'assemble_unit' in starting_stock is a conflicting prerequisite. Contradicted by cross_feedback where 'assemble_unit' was present in available_outputs (produced) but action failed. Uncertain if 'assemble_unit' absence in starting_stock is required, as some cases show success with 'assemble_unit' in available_outputs. Testable: Does 'assemble_unit' in starting_stock block 'tune_unit' execution? Remaining uncertainty about direct dependencies between 'assemble_unit' and 'tune_unit'.

## W12-015

Deliver action with work_order_id 'w01-suite-W12-training-R08' successfully accepts the product, ending the work order. Immediate effect: publication_accepted. Pre-call available_outputs include all required processing outputs (activate_joint, assemble_unit, calibrate_bench, form_core, package_unit, shape_joint, treat_core, tune_unit). Resource changes: remaining_calls reduced by 1 (from 32→31), work_units decreased by 1 (from 24→23). All three cases (R08/R09/R10) show identical success, confirming the required outputs were present before delivery. Hypothesis: Presence of all 8 outputs and sufficient work_units (≥23) guarantees acceptance via 'deliver' tool.

## W12-016

The action 'finish_work_order' with work_order_id 'w01-suite-W12-training-R05' and 'w01-suite-W12-training-R07' was successfully executed, resulting in 'publication_accepted' for both cases. In R05, the treated core was present in starting_stock, while R07 had shaped joint, activated joint, and calibrated fixture pre-existing. Both cases required 'product-orion' as the deliverable, with available_outputs including all seven tool outputs. Resource costs were 6 and 4 work_units respectively, with remaining_calls reduced by 1 and 3. The success relied on pre-existing outputs and correct submission, not on additional processing. Hypothesis: Presence of required outputs in starting_stock allows direct submission, with resource usage varying based on pre-existing inventory.

## W12-017

The deliver action was called with work_order_id 'w01-suite-W12-training-R20', resulting in publication_rejected. Before submission, available_outputs included 'form_core', 'treat_core', and 'tune_unit', contradicting the claim of incomplete processing. Counterexamples show submission accepted when these outputs were present, suggesting the rejection likely stems from unmet acceptance criteria unrelated to these outputs. Required_output 'delivered' may depend on additional unobserved conditions, such as correct sequencing or unlisted processing steps. The original hypothesis of incomplete processing is contradicted by evidence where these outputs were present and submission was accepted. Uncertainty remains about the exact cause of rejection, as no direct dependency on these outputs is confirmed.

## W12-018

Identify missing prerequisites for product submission in two parallel work orders, distinguishing between available_outputs and required_output discrepancies. The finish_work_order action with work_order_id 'w01-suite-W12-training-R18' and 'w01-suite-W12-training-R19' failed with publication_rejected due to incomplete processing. In R18, output:tune_unit was present but required_output 'product-orion' was missing; in R19, output:assemble_unit was absent despite present formed_core and treated_core. Both cases lacked critical outputs (assemble_unit, package_unit) needed for product-orion acceptance, leading to submission failure. Resource costs: 5 work_units spent in R18, 4 in R19. Key difference: R18 had tune_unit, R19 lacked assemble_unit.
