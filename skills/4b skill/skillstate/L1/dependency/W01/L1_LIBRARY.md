# L1 Skill Library

## W01-001

The action 'assemble_unit' failed with 'candidate_void' in both cases (R13 and R14) due to missing prerequisites. The required output 'output:assemble_unit' could not be produced because the starting_stock lacked necessary pre-processing steps (e.g., form_core or treat_core in R13, and missing steps beyond treated_core in R14). This resulted in a work_order_ended status, with work_units reduced by 1 (R13: 20→19, R14: 21→20) and remaining_calls decreased by 1 in each case. The failure was confirmed by the 'missing_processing_prerequisite' terminal_cause, with no outputs added or removed. A hypothesis is that the absence of form_core or treat_core in R13 and incomplete processing in R14 prevented the assembly step from completing, despite the treated_core being present in R14.

## W01-002

The action 'form_core' was attempted with work_order_id 'w01-suite-W01-training-R11', but failed as a 'candidate_void' due to a missing prerequisite. Pre-call available_outputs included 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint'. The operation consumed 1 work_unit and 1 remaining_call, ending the work_order_ended flag. The failure is attributed to 'missing_processing_prerequisite', likely requiring prior calibration or shaping steps not completed. Hypothesis: The 'calibrate_bench' or 'shape_joint' outputs must be validated before 'form_core' can succeed, as they are listed in starting_stock but unconfirmed in pre-call inventory.

## W01-003

The action 'package_unit' failed with status 'candidate_void' due to a missing processing prerequisite. Pre-call inventory showed 'output:treat_core' and 'output:form_core' were present, but required intermediate steps (e.g., 'treat_core', 'form_core') were not completed. This prevented the packaging station from producing 'output:package_unit', leading to a failed submission. The work_order ended with 5 work units consumed and 27 remaining calls. The failure was confirmed by the 'terminal_cause' 'missing_processing_prerequisite', indicating unmet dependencies for the packaging step.

## W01-004

The action 'shape_joint' failed due to a missing prerequisite. The required output 'output:shape_joint' could not be produced because the prerequisite processing (e.g., 'treat_core') was not completed, despite the treated core being present in starting_stock. Pre-call inventory included 'output:calibrate_bench', 'output:form_core', and 'output:treat_core', but 'form_core' was removed post-failure. The operation status was 'candidate_void' with 3 work units spent, and the work_order ended with a terminal cause of 'missing_processing_prerequisite'. A hypothesis: the failure stems from an unmet dependency on 'treat_core' not being fully processed before 'shape_joint' was called, even though the treated core was available in starting_stock.

## W01-005

The 'tune_unit' action failed in both cases (R15 and R16) due to missing prerequisites. In R15, the required 'output:tune_unit' was absent from starting_stock, and in R16, while 'treated_core' and 'formed_core' were present, the 'tune_unit' output was still missing. Immediate effects included 'candidate_void' status, work_units reduced by 1, and remaining_calls decreased. The failure was attributed to 'missing_processing_prerequisite', indicating the required output was not generated. Key evidence: available_outputs in R15 lacked 'tune_unit', and R16's starting_stock did not include it despite other outputs. The hypothesis is that 'output:tune_unit' must be explicitly produced via 'tune_unit' processing to avoid failure.

## W01-006

The action 'activate_joint' was executed with work_order_id 'w01-suite-W01-training-R03', producing output:activate_joint and consuming 1 work unit and 1 remaining call. This added the output to available_outputs, reducing work_units from 24 to 23 and remaining_calls from 32 to 31. The operation status was 'processing_completed', confirming the joint activation succeeded. A hypothesis is that the presence of the required output and sufficient resources (work_units ≥1, remaining_calls ≥1) enables this action, with no missing prerequisites in this case.

## W01-007

The action 'assemble_unit' was executed, producing 'output:assemble_unit' by running the assembly station. This added the output to available_outputs, reduced remaining_calls by 1 (from 32 to 29 in R05, 30 to 29 in R07, etc.), and decreased work_units by 1 (from 24 to 23 in R05, 24 to 22 in R07, etc.). The operation status was 'processing_completed' across all cases, with no failures or missing prerequisites identified in the pre-call inventory. The immediate effect confirmed the output addition and resource consumption, aligning with the tool's defined output and resource cost rules.

## W01-008

The calibrate_bench tool was executed across 13 work orders, producing output:calibrate_bench in all cases. Each invocation consumed 1 work unit and 1 remaining call, adding the output to available_outputs. While the required_output varied per work order (e.g., output:form_core, product-nova), calibration was consistently applied as a prerequisite. The action succeeded in all 13 cases, with feedback scores ranging from 0.0 to 0.714. The calibration output was a shared resource across multiple workflows, indicating its foundational role in enabling subsequent processing steps like form_core and assemble_unit. A hypothesis is that calibration is a required baseline operation for all work orders, even when not explicitly stated in their starting_stock.

## W01-009

The action 'form_core' was executed in 10 cases, adding 'output:form_core' to available_outputs in each, reducing work_units by 1 and remaining_calls by 1. All instances resulted in 'processing_completed' with no failures. The pre-call inventory included 'output:treat_core' in 9 cases and 'output:activate_joint' in 5, alongside work_units counts of 23-24. The hypothesis is that the presence of 'output:treat_core' and sufficient work_units (≥24) enables 'form_core' to succeed, aligning with the required_output 'output:form_core' in all cases.

## W01-010

The 'package_unit' action was executed with the work_order_id 'w01-suite-W01-training-R08', producing 'output:package_unit' and consuming 1 work unit and 1 remaining call. The action succeeded, adding 'output:package_unit' to available_outputs while reducing work_units to 19 and remaining_calls to 27. Pre-call inventory confirmed the presence of treated core, formed core, and activated joint in starting_stock, satisfying prerequisites for packaging. The output 'output:package_unit' is now available, and the work_order remains active with no failures. A testable hypothesis: if 'output:package_unit' is present and 'deliver' submission tool is valid, the product meets delivery requirements.

## W01-011

The 'shape_joint' action was executed with the work_order_id 'w01-suite-W01-training-R04', producing 'output:shape_joint' and consuming one remaining call and one work unit. The operation succeeded, adding the output to available_outputs. The action's success depends on the presence of the activated joint output from starting_stock, which was confirmed in all cases. The immediate effect included the addition of 'output:shape_joint' and a decrement in work_units (from 24 to 23) and remaining_calls (from 32 to 31). No prerequisites were missing, as the required input ('activated joint') was present in all tested scenarios. The output is now available for subsequent processing steps.

## W01-012

The action 'treat_core' was executed with the work_order_id 'w01-suite-W01-training-R01' (and similar IDs across cases), adding 'output:treat_core' to available_outputs, consuming 1 work unit and 1 remaining call. Immediate effect: processing_completed. Pre-call inventory included 'available_outputs': [], post-call: ['output:treat_core']. No failures or missing prerequisites identified in the confirmed cases. Hypothesis: The presence of 'output:activate_joint' in starting_stock (in some cases) does not preclude 'treat_core' execution, as it was successfully added in all tested scenarios without conflict.

## W01-013

The 'tune_unit' action was executed for work_order_id 'w01-suite-W01-training-R07' (Product acceptance) and 'w01-suite-W01-training-R20' (Product delivery), producing 'output:tune_unit' in all cases. Immediate effects included adding 'output:tune_unit' to available_outputs, consuming 1 work_unit, and reducing remaining_calls by 1. Pre-call inventory confirmed the presence of required starting_stock (e.g., 'treated core', 'formed core', 'activated joint') in all cases, enabling successful processing. The operation status was 'processing_completed' across all 5 cases, with no failures or resource depletion. A testable hypothesis: the presence of pre-existing core and joint outputs in starting_stock (as confirmed in 4/5 cases) allows 'tune_unit' to succeed, while missing inputs in one case (R10) would prevent processing.

## W01-014

The 'deliver' action was executed with work_order_id 'w01-suite-W01-training-R08', submitting the product for delivery acceptance. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:treat_core', and others. The submission resulted in 'publication_accepted', ending the work_order_ended state. Remaining_calls decreased by 1 (from 27 to 26), and work_units remained at 19. No outputs were added or removed; the deliver tool's success relied on pre-existing qualified outputs and sufficient resources. The action's success was confirmed by the 'publication_accepted' status, with no irreversible failures or resource depletion.

## W01-015

Submit the stated product target for acceptance using the finish_work_order tool when all required outputs are present in available_outputs, resulting in publication_accepted.

## W01-016

The 'deliver' action was called with work_order_id 'w01-suite-W01-training-R20', resulting in 'publication_rejected' due to the product failing delivery acceptance. Before the call, available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit'. The required output 'delivered' was not met, likely because critical processing steps (e.g., assembling, calibrating, forming) were incomplete despite the activated joint being present in starting_stock. Resources: work_units dropped from 24 to 18, remaining_calls decreased from 32 to 25. The rejection indicates the product lacked qualification for delivery, necessitating further processing to fulfill the 'Produce and deliver one qualified product' target.

## W01-017

Both cases failed to complete required processing steps for product acceptance. In R18, finishing the work order without assembling_unit or packaging_unit (required for product-luma) resulted in publication_rejected. In R19, finishing without completing all required outputs for product-nova (e.g., missing assemble_unit or package_unit) also failed. The immediate effect was publication_rejected due to unmet acceptance criteria, with available_outputs missing critical components like assemble_unit and package_unit. The hypothesis is that incomplete processing steps (e.g., missing form_core or treat_core) prevent submission, as evidenced by the 0.6/0.714 process scores and 4/6 required outputs unfulfilled.
