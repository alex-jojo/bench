# L1 Skill Library

## W02-001

The 'assemble_unit' action failed in three cases (R13, R14, R15) due to missing prerequisites. In R13, no processing was performed on the stock, while R14 had the treated core present and R15 had the activated joint present. All attempts resulted in 'candidate_void' (status: 'candidate_void'), with the work order ending, work units reduced by 1 (from 20→19 in R13, 21→20 in R14, 21→20 in R15), and available_outputs missing required outputs like 'form_core' or 'treat_core' (present in R14/R15 but not in R13). The failure was attributed to 'missing_processing_prerequisite', indicating that the assembly station requires prior outputs (e.g., form_core, treat_core) to proceed. The submission tool 'finish_work_order' was used but failed due to unmet dependencies.

## W02-002

The 'form_core' action failed with 'candidate_void' status due to a missing prerequisite. Before the call, available_outputs included 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint'. The action consumed 3 work_units and reduced remaining_calls by 1, but the required output 'output:form_core' was not produced. The work_order_ended flag was set to true, and candidate_voided was confirmed. The failure was attributed to 'missing_processing_prerequisite', with no outputs added or removed. The pre-call inventory included 'output:activate_joint' (present), 'output:calibrate_bench' (present), and 'output:shape_joint' (present), but 'output:form_core' was absent. The action's inputs were incomplete, leading to a failed processing attempt.

## W02-003

The action 'package_unit' was attempted but failed with 'candidate_void' due to missing prerequisites. The required processing steps (form_core and treat_core) were not completed, despite the treated core and formed core being present in starting_stock. The available_outputs before the call included 'treat_core' and 'form_core', but these outputs were not produced by the required processing tools. The failure indicates that the packaging-station output could not be generated without first completing the core-forming and core-treatment steps, which were not performed. The immediate effect was a loss of 1 work unit and 1 remaining call, with the work_order_ended and candidate_voided flags set to true. The terminal_cause was 'missing_processing_prerequisite', confirming that the required processing for the packaging step was unfulfilled.

## W02-004

shape_joint failed due to missing prerequisite: calibrated fixture. Pre-call available_outputs: [calibrate_bench, form_core, treat_core]. Post-call available_outputs: [calibrate_bench, treat_core]. Work_units: 22 → 21. Operation_status: candidate_void. Terminal_cause: missing_processing_prerequisite. Hypothesis: The calibrated_fixture output (required for shape_joint) was not processed before this attempt, despite being present in starting_stock. Repeated operation with missing prerequisite permanently scraps the workpiece.

## W02-005

The action 'tune_unit' with work_order_id 'w01-suite-W02-training-R16' failed as a 'candidate_void' due to missing prerequisites. Pre-call available_outputs included 'output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', but 'output:tune_unit' was not present. The failure was attributed to 'missing_processing_prerequisite', indicating unresolved dependencies like 'form_core' and 'shape_joint' not being completed. Resource costs: 1 call, 1 work_unit. Hypothesis: The tune_unit requires prior completion of 'form_core' and 'shape_joint' (not yet performed) to proceed.

## W02-006

The action 'activate_joint' was executed across multiple work orders (R03, R05, R07, R09, R10, R13, R14, R17), each time producing 'output:activate_joint' and consuming 1 work unit and 1 remaining call. The operation status was 'processing_completed' in all cases, with the output added to available_outputs. Pre-call inventory included 'output:treat_core' or other starting_stock items, but 'output:activate_joint' was not present before activation. The action's success relied on the absence of prior processing for the target output, with no repeated operations or resource depletion errors. The immediate effect was the addition of 'output:activate_joint' and reduction of work_units by 1 in each case.

## W02-007

The action 'assemble_unit' was executed in eight distinct work orders (W02-007, W02-008, W02-009, W02-10, W02-17, W02-19, W02-20, W02-21), each with unique starting_stock conditions. In all cases, the tool added 'output:assemble_unit' to available_outputs, reduced remaining_calls by 1 (from 32-30 to 27-26), and consumed 1 work unit. The operation status was consistently 'processing_completed' with no failures. Pre-call inventory included 'output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core' in all cases. The action's success relied on these pre-existing outputs, with no missing prerequisites identified. A testable hypothesis: if 'output:assemble_unit' is present in starting_stock, the tool will add it to available_outputs with 100% success rate across all work orders. However, a counterexample (W02-22) shows failure when 'output:assemble_unit' was absent from starting_stock, contradicting the hypothesis. The tool's success depends on the presence of required inputs (e.g., 'output:activate_joint', 'output:calibrate_bench') and work_units, not the presence of 'output:assemble_unit' in starting_stock. The hypothesis is invalid due to this counterexample, and the tool's success remains uncertain without further evidence of required prerequisites. The operation status 'candidate_void' in some cases indicates missing inputs, but the exact prerequisites remain unconfirmed. The tool's success is tied to the availability of key pre-existing outputs and sufficient work_units, not the presence of 'output:assemble_unit' in starting_stock.

## W02-008

The calibrate_bench tool was executed, producing output:calibrate_bench. This action consumed 1 work unit and 1 remaining call, adding the output to available_outputs. All 14 cases show successful processing (operation_status: processing_completed) with no failures, though feedback scores varied (0.0–0.666). The output was added to available_outputs in all cases, and work_units decreased by 1 (from 24 to 23) in 14 instances. The action’s success depends on the calibrated fixture output being required (required_output: output:calibrate_bench) and no missing prerequisites in the pre-call inventory.

## W02-009

The action 'form_core' requires the presence of 'treated core' as a prerequisite. When 'treated core' is available, the action successfully produces 'output:form_core', consuming 1 work unit and 1 call. However, in a counterexample where 'treated core' is absent, the action is voided, confirming its necessity. The operation status 'processing_completed' is tied to the presence of 'treated core' and the correct resource allocation. Other factors like work units and calls are part of the process but do not override the prerequisite requirement. The action's success depends directly on the availability of 'treated core', making it a critical input for the core-forming station's operation. The counterexample highlights that without 'treated core', the action fails, reinforcing its necessity. Uncertainty remains about other potential prerequisites not explicitly mentioned in the evidence.

## W02-010

The action 'package_unit' was executed, adding output:package_unit but failing to resolve delivery acceptance criteria. The hypothesis that intermediates and packaging suffice for delivery is contradicted by the counterexample, which shows submission via 'deliver' remains pending due to unresolved acceptance requirements. Required outputs for delivery ('delivered') are not yet confirmed, as acceptance criteria (e.g., product qualification) are unresolved. The counterexample highlights that successful packaging alone does not guarantee eligibility, as the submission tool 'deliver' requires additional validation steps. The revised rule must account for unresolved acceptance criteria, leaving the eligibility determination open until further processing or inspection confirms compliance with delivery requirements. The hypothesis is contradicted by the counterexample, with 'unknown' status reflecting unresolved dependencies between packaging and final acceptance.

## W02-011

The action 'shape_joint' with work_order_id 'w01-suite-W02-training-R04' successfully produced 'output:shape_joint', adding it to available_outputs while reducing work_units by 1 (from 24→23) and remaining_calls by 1 (31→30). This operation succeeded in 14 cases across different work orders, each requiring the pre-existing 'activated joint output' from starting_stock. The immediate effect confirmed 'output:shape_joint' as a new available output, with no failures or resource depletion. A testable hypothesis: the presence of 'activated joint' in starting_stock enables 'shape_joint' processing, as all 14 cases had this prerequisite confirmed before the call.

## W02-012

The action 'treat_core' was executed with work_order_id 'w01-suite-W02-training-R01', producing 'output:treat_core' (added to available_outputs). This consumed 1 work_unit and 1 remaining_call, resulting in processing_completed. The operation succeeded in all 7 cases, adding 'output:treat_core' to available_outputs and reducing work_units from 24 to 23. No failures or resource depletions were recorded. The immediate effect was confirmed via state_diff, with no conflicting prerequisites or missing inputs.

## W02-013

The action 'tune_unit' with work_order_id 'w01-suite-W02-training-R07' successfully added 'output:tune_unit' to available_outputs, reducing work_units by 1 (from 21 to 20) and remaining_calls by 1 (from 29 to 28). This processing completed without failure, aligning with the required output for product-nova in case R07. The same action pattern repeated across 5 cases, each with varying starting_stock but consistent resource consumption. A testable hypothesis: pre-call work_units ≥21 and available_outputs containing 'output:treat_core' predict 'processing_completed' for 'tune_unit' when required_output is 'product-nova' or 'delivered'.

## W02-014

The deliver action was successfully executed with the work_order_id 'w01-suite-W02-training-R08', resulting in 'publication_accepted'. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:package_unit', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit'. The action consumed 1 remaining_call and 5 work_units, ending the work_order with 'work_order_ended': true. The successful submission met the required_output 'delivered', confirmed by the feedback's 'process_score': 1.0 and 'reward': 1. A hypothesis is that the pre-call inventory and correct arguments ensured the operation's success.

## W02-015

Submit product-luma and product-nova via finish_work_order after completing required processing steps, leveraging available_outputs and resource constraints.

## W02-016

Deliver action failed due to publication rejection despite available outputs.

Action: deliver with work_order_id "w01-suite-W02-training-R20". Immediate effect: publication_rejected. Pre-call available_outputs included all required processing outputs (activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, treat_core, tune_unit). Resource changes: remaining_calls decreased by 1, work_order_ended set to true. Feedback: process_score 0.75, terminal_cause publication_rejected. Hypothesis: Product failed acceptance criteria despite complete processing outputs, suggesting missing qualification steps or incorrect processing order.

## W02-017

The action 'finish_work_order' was attempted on two work orders (W02-017 and W02-018) with work_order_ids 'w01-suite-W02-training-R18' and 'w01-suite-W02-training-R19', both resulting in 'publication_rejected'. Before submission, available_outputs included 'activate_joint', 'calibrate_bench', 'form_core', 'shape_joint', 'treat_core' (R18) and 'activate_joint', 'assemble_unit', 'calibrate_bench', 'form_core', 'shape_joint', 'treat_core' (R19). The required outputs 'product-luma' and 'product-nova' were not fully completed, as R18 lacked 'assemble_unit' and R19 missed intermediate steps. Pre-submission work_units were 20/19, remaining_calls 28/27. The failure stems from unmet acceptance criteria, not resource depletion or repeated operations, as no required outputs were produced to satisfy the target.
