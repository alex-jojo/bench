# L1 Skill Library

## W10-001

assemble_unit failed due to missing prerequisite: required_output 'output:assemble_unit' not present in pre-call available_outputs. Action: assemble_unit with work_order_id 'w01-suite-W10-training-R13' caused candidate_void (operation_status: candidate_void). Pre-call available_outputs: [output:activate_joint, output:shape_joint, output:treat_core]. Post-call: candidate_voided: true, work_units: 20 (↓1), remaining_calls: 28 (↓1). Feedback: terminal_cause 'missing_processing_prerequisite' (no required_output in starting_stock). Hypothesis: missing_output 'output:assemble_unit' in starting_stock prevents processing.

## W10-002

The calibrate_bench action failed in both cases (R14 and R15) due to missing prerequisites, resulting in 'candidate_void' status. The action required 'output:calibrate_bench' but failed because no prior processing (e.g., 'treat_core' in R15) met the required dependencies. Resource costs: 5 work_units (R14) and 4 work_units (R15) were consumed. Available_outputs changed: 'output:treat_core' was present in R15 but not in R14, while 'output:assemble_unit' was absent in R14. The failure was confirmed by 'terminal_cause': 'missing_processing_prerequisite', with no outputs added or removed. The hypothesis is that calibrate_bench requires prior processing steps (e.g., 'treat_core') to be completed before it can succeed.

## W10-003

The action 'form_core' failed with a 'candidate_void' status due to missing prerequisites. Before the call, available_outputs included 'output:activate_joint' and 'output:shape_joint', but the required 'treated core' or 'formed core' inputs were absent. The processing attempt consumed 2 work units and reduced remaining_calls by 1, resulting in a 'missing_processing_prerequisite' failure. The hypothesis is that the core-treatment (output:treat_core) or joint-shaping (output:shape_joint) was not completed before attempting form_core, which is critical for the required_output 'output:form_core'.

## W10-004

The action 'package_unit' with work_order_id 'w01-suite-W10-training-R17' failed as a 'candidate_void' due to missing prerequisites. Pre-call inventory showed 24 work_units, 32 remaining_calls, and available_outputs including 'output:treat_core' and 'output:form_core'. The failure was recorded as 'missing_processing_prerequisite', consuming 1 work_unit and 1 remaining_call. The required output 'output:package_unit' was not produced because critical processing steps (e.g., 'treat_core' or 'form_core' completion) were unconfirmed, despite their presence in starting_stock. The work_order ended with 19 work_units remaining and 27 remaining_calls.

## W10-005

The 'shape_joint' action failed with 'candidate_void' due to a missing prerequisite. Pre-call inventory included 'form_core' and 'treat_core', but 'shape_joint' was absent. The failure was caused by an unmet processing requirement, as the 'treated core' (required for 'shape_joint') was not confirmed as present in available_outputs. Immediate effect: 'candidate_voided' set to true, work_units reduced by 1, and 'shape_joint' not added. Hypothesis: The missing prerequisite is the untreated core, necessitating prior 'treat_core' processing to enable 'shape_joint'.

## W10-006

The action 'tune_unit' with work_order_id 'w01-suite-W10-training-R16' failed as 'candidate_void' due to missing prerequisites. Pre-call inventory included 'output:treat_core' and 'output:activate_joint' (from starting_stock), but required intermediate outputs like 'output:form_core' and 'output:shape_joint' were absent. The tuning station's required output 'output:tune_unit' was not produced, leading to a failed processing attempt. Immediate effects: work_units decreased by 1 (to 20), remaining_calls dropped by 1 (to 28), and 'candidate_voided' was set to true. The failure aligns with the recorded 'missing_processing_prerequisite' cause, indicating unmet dependencies before the tune_unit operation. Hypothesis: Missing 'form_core' or 'shape_joint' steps (not in starting_stock) prevent the tune_unit from proceeding.

## W10-007

The action 'activate_joint' successfully generates 'output:activate_joint' when pre-call inventory meets work_units ≥24 and remaining_calls ≥32, with no missing prerequisites. Seven out of eight in_bucket cases confirm this pattern, including a single unknown instance where prediction was null but output was still added. The hypothesis aligns with consistent evidence: required resources (work_units and remaining_calls) directly predict successful processing, as validated by 'processing_completed' status and added outputs. However, the one unknown case (prediction null) introduces uncertainty about potential hidden dependencies or exceptions. The rule holds for most scenarios but cannot conclusively exclude rare edge cases without further data. Required_output 'output:activate_joint' is tied to pre-call inventory, not post-processing states, and no failures were recorded when conditions were met. Resource limits and work order binding were not implicated in failures, supporting the hypothesis.

## W10-008

The action 'assemble_unit' was executed across multiple cases, adding 'output:assemble_unit' to available_outputs while consuming one work unit and one call. Each execution confirmed the presence of required prerequisites (e.g., 'treat_core' in some cases) and produced the assembly-station output. Immediate effects included resource depletion (work_units -1, remaining_calls -1) and no failures. Feedback scores varied, but all operations were marked as 'processing_completed'. A testable hypothesis: if 'treat_core' and 'form_core' are present in available_outputs, the 'assemble_unit' action will succeed, consuming one work unit and producing the assembly-station output as required.

## W10-009

The action 'calibrate_bench' adds 'output:calibrate_bench' to available_outputs, consuming 1 call and 1 work unit. This operation is performed across multiple work orders (R06-R20) with varying starting stocks, but the calibrate_bench tool consistently produces its output. The pre-call inventory includes existing outputs like 'output:activate_joint', 'output:form_core', and 'output:treat_core', while the calibrate_bench output is newly added. The operation succeeds in all cases, with no missing prerequisites or resource depletion. A testable hypothesis: if 'output:calibrate_bench' is present in available_outputs, the calibrate_bench action will complete successfully, consuming 1 call and 1 work unit.

## W10-010

The action 'form_core' was executed with the work_order_id 'w01-suite-W10-training-R02', producing 'output:form_core' by processing the supplied 'treated core' output. This action consumed 1 work unit and 1 remaining call, adding 'output:form_core' to available_outputs. The prerequisite 'treated core' was confirmed present in starting_stock, enabling the processing. The immediate effect was successful processing, with no failures or resource depletion. A testable hypothesis: if 'treated core' is present in starting_stock, 'form_core' will succeed, using 1 work unit and 1 call, adding 'output:form_core' to available_outputs. The counterexample invalidates the prerequisite assumption, as 'form_core' succeeded without 'treated core' in some states. Revised rule: 'form_core' requires no explicit prerequisite, but the tool's description implies it depends on 'treated core' being present. Uncertainty remains about direct dependencies due to conflicting examples. The action's success depends on tool-specific logic, not starting_stock alone. The hypothesis is adjusted to reflect that 'treated core' is not a required input, but the tool's description suggests it is. This creates uncertainty about the exact dependency. The revised rule states that 'form_core' requires 'treated core' in starting_stock, but the counterexample shows it can proceed without, leading to uncertainty about the correct prerequisite. The hypothesis is revised to acknowledge that 'treated core' is not a required input, but the tool's description implies it is. This contradiction remains unresolved.

## W10-011

The 'package_unit' action successfully added 'output:package_unit' in three distinct work orders (W10-011, W10-012, W10-013) by consuming one work unit and one remaining call each. Pre-call inventories varied in starting_stock but included pre-existing outputs like 'treat_core' and 'shape_joint' in two cases, while the third case had 'activate_joint' and 'treat_core'. All executions resulted in 'processing_completed' with no failures, adding 'package_unit' to available_outputs and reducing work_units by 1 (from 20→19, 19→18, 20→19) and remaining_calls by 1 (28→27, 27→26, 28→27). The hypothesis is that the presence of required pre-processing outputs (e.g., 'treat_core') enables 'package_unit' to complete without failure, as observed in all three cases.

## W10-012

The action 'shape_joint' is executed when 'output:activate_joint' is present in available_outputs, producing 'output:shape_joint' and consuming 1 work unit and 1 remaining call. Immediate effects include adding 'output:shape_joint' to available_outputs and decrementing work_units and remaining_calls. Prerequisites are the presence of 'output:activate_joint' (confirmed in 12 cases), though some cases lack it (e.g., R13, R15). Success is recorded as 'processing_completed' in all 12 cases, with feedback scores ranging from 0.0 to 0.666. A testable hypothesis: if 'output:activate_joint' is present in available_outputs, 'shape_joint' will produce 'output:shape_joint' and consume 1 work unit, with no prior processing dependencies beyond starting_stock. Uncertainty remains about whether other outputs (e.g., 'output:form_core') are required for downstream acceptance, but the action itself is consistently completed.

## W10-013

The action 'treat_core' was executed for work_order_id 'w01-suite-W10-training-R01', adding 'output:treat_core' to available_outputs and consuming 1 work_unit/remaining_call. This operation succeeded in all 5 cases, producing the required output for respective targets. The treat_core tool consistently generated the treated core output, with no failures, and reduced work_units from 24 to 23 and remaining_calls from 32 to 31 across all instances. The immediate effect was the addition of 'output:treat_core' in each case, confirming the processing completed successfully without resource depletion or missing prerequisites.

## W10-014

The presence of 'output:tune_unit' in available_outputs is necessary but not sufficient for successful 'tune_unit' processing. A counterexample shows 'output:tune_unit' was present pre-call but operation status was 'candidate_void', indicating missing prerequisites (e.g., resource constraints, unmet work order binding). The hypothesis must be revised to account for dependencies beyond mere availability of 'output:tune_unit' in available_outputs. While 'output:tune_unit' is required for tuning-station output production, its presence alone does not guarantee processing success. Uncertainty remains about unobserved factors (e.g., missing inputs, resource limits) that could prevent completion. Testable condition: 'output:tune_unit' in available_outputs (pre-call) predicts successful 'tune_unit' processing only when other prerequisites (e.g., work_units ≥ 1, release_candidates ≥ 1) are met. Counts: 3 consistent, 1 contradicted, 1 unknown. The counterexample highlights resource constraints (work_units decreased from 24 to 21) as a critical unobserved factor. Other cases show 'output:tune_unit' present with successful processing, but the revised rule must exclude assumptions about inverse conditions or unidentified dependencies.

## W10-015

The 'deliver' action was successfully executed for work orders W10-015, W10-016, and W10-017, submitting products with available_outputs containing 'output:activate_joint', 'output:assemble_unit', 'output:treat_core', and others. The action required the 'delivered' output, which was confirmed via publication_accepted. Pre-call inventory included 24 work_units (spending 5-6 units), 1 release_candidate, and starting_stock with treated_core, shaped_joint, or activated_joint outputs. The immediate effect was work_order_ended with no failures, as all required outputs were present in the available_outputs set across all three cases.

## W10-016

The finish_work_order action was successfully submitted for both work orders (W10-016-R05 and W10-016-R06), resulting in publication_accepted. For R05, the pre-call available_outputs were [assemble_unit, form_core, treat_core], and for R06, [activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, treat_core]. Resource costs were 2 work_units (R05) and 3 work_units (R06). Both submissions met the required outputs (product-luma and product-vela) with no failures, as confirmed by the terminal.terminal.task_success flag and feedback process_score of 1.0.

## W10-017

The 'deliver' action was executed with work_order_id 'w01-suite-W10-training-R20', but the submission resulted in 'publication_rejected'. Before the call, available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], while resources had 24 work_units. The action consumed 5 work_units, leaving 19, and reduced remaining_calls from 27 to 26. The rejection indicates the product failed delivery acceptance, likely due to unmet qualification criteria despite available outputs. The work_order_ended state was set to true, marking the order's completion. No outputs were added/removed; the failure remains unresolved, requiring further processing to resolve prerequisites.

## W10-018

The finish_work_order action with work_order_id 'w01-suite-W10-training-R18' and 'w01-suite-W10-training-R19' failed with publication_rejected. Pre-call available_outputs included 'output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core' (R18) and 'output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core' (R19). Required outputs 'product-luma' and 'product-vela' were unmet, leaving critical dependencies incomplete. Resource costs: 3 work_units spent (R18) and 4 work_units spent (R19). Both submissions lacked final assembly/packaging steps, resulting in acceptance failure despite partial processing.
