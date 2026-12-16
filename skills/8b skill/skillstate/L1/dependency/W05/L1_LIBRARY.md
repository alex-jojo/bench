# L1 Skill Library

## W05-001

assemble_unit failed due to missing prerequisites in both cases R13 and R14. The action 'assemble_unit' was attempted with work_order_id 'w01-suite-W05-training-R13' and 'w01-suite-W05-training-R14', but both resulted in 'candidate_void' status. For R13, the available_outputs included 'output:activate_joint', 'output:shape_joint', and 'output:treat_core', but lacked 'output:form_core' and 'output:calibrate_bench' required by the tool's acceptance rules. For R14, available_outputs had 'output:calibrate_bench', 'output:form_core', and 'output:treat_core', but missing 'output:activate_joint' and 'output:shape_joint'. The terminal_cause was 'missing_processing_prerequisite', and both cases consumed 1 work_unit (R13: 23→22, R14: 22→21) and reduced remaining_calls by 1. The hypothesis is that 'assemble_unit' requires all listed outputs in its acceptance rule to be present before execution, which were not fulfilled in either case.

## W05-002

The action 'calibrate_bench' was executed with work_order_id 'w01-suite-W05-training-R15', resulting in a 'candidate_void' status due to a missing prerequisite. The pre-call inventory included 'output:activate_joint', 'output:shape_joint', and 'output:treat_core', but these were removed post-action. Work units decreased by 1 (to 20), remaining calls dropped by 1 (to 28), and the work_order_ended flag was set to true. The failure stemmed from an unmet processing requirement, as evidenced by the 'terminal_cause' field indicating 'missing_processing_prerequisite'. The operation consumed 1 work unit, and the submission tool 'finish_work_order' was not utilized due to the voided state.

## W05-003

form_core failed due to missing prerequisite output:form_core, resulting in candidate_void status with work_units and remaining_calls decrement.

## W05-004

package_unit with work_order_id w01-suite-W05-training-R18 failed as candidate_void due to missing_processing_prerequisite. The action attempted to produce output:package_unit but required inputs were incomplete. Available_outputs before the call included treated_core but lacked the necessary dependencies for packaging. The operation consumed 1 work_unit and 1 call, leaving work_units:18 and remaining_calls:26. The terminal_cause indicated the prerequisite for package_unit was unmet, resulting in a voided candidate status without completing the required output.

## W05-005

shape_joint failed due to missing_processing_prerequisite. The action 'shape_joint' was attempted but resulted in 'candidate_void' status. Pre-call available_outputs included ['output:calibrate_bench', 'output:form_core', 'output:treat_core'], but the required input for 'shape_joint' (likely 'output:treat_core' or additional dependencies) was insufficient. The work_order_ended and candidate_voided flags were set, consuming 1 remaining_call and 1 work_unit. The failure indicates a prerequisite gap, as 'shape_joint' requires unmet processing steps to produce 'output:shape_joint'.

## W05-006

tune_unit failed due to missing prerequisites. The action 'tune_unit' resulted in 'candidate_void' status, indicating a missing processing prerequisite. Pre-call inventory showed 'output:treat_core' was present, but required outputs like 'output:form_core' or 'output:shape_joint' (depending on case) were unprocessed. The feedback explicitly cited 'missing_processing_prerequisite' as the terminal cause, confirming the action could not complete without these inputs. Available_outputs before the call included 'output:form_core' in R16 and 'output:assemble_unit' in R17, but neither case had all required dependencies for 'tune_unit'. The work_order_ended and candidate_voided flags were set, with work_units and remaining_calls reduced, but the deliverable was not submitted. This aligns with the hypothesis that incomplete prior processing (e.g., unprocessed joints or cores) caused the failure.

## W05-007

The action 'activate_joint' with work_order_id 'w01-suite-W05-training-R03' successfully produced 'output:activate_joint', reducing remaining_calls by 1 and work_units by 1. The operation status is processing_completed, with no failures recorded. The added output is explicitly listed in available_outputs, and resource consumption aligns with the tool's defined cost.

## W05-008

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W05-training-R05', producing 'output:assemble_unit'. This added the assembly-station output to available_outputs, consumed 1 remaining call and 1 work unit, reducing totals to 28 calls and 20 work units. The operation completed successfully without irreversible failure.

## W05-009

Calibrating the bench is a prerequisite step that adds the calibrated fixture output to available resources, consuming one work unit and one remaining call. This action is consistently executed across multiple work orders, ensuring fixture readiness for subsequent processing steps like assembly or tuning.

## W05-010

form_core execution with work_order_id: w01-suite-W05-training-R02

Action: form_core
Arguments: {"work_order_id":"w01-suite-W05-training-R02"}
Immediate Effect: Added output:form_core, removed: [], work_units: -1, remaining_calls: -1. Pre-call inventory included output:treat_core (starting_stock), enabling successful processing. Hypothesis: Presence of output:treat_core in starting_stock directly triggers form_core completion, as evidenced by 5/10 cases showing identical resource deltas and output addition after prerequisite availability.

## W05-011

The **package_unit** action was executed, producing the **output:package_unit** and consuming 1 work unit and 1 remaining call. The operation completed successfully (**processing_completed**), adding the packaging-station output to available_outputs while reducing work_units from 20→19 and remaining_calls from 28→27. Feedback indicated a process score of 0.833 and a reward of 1, reflecting efficient resource allocation. This step aligns with the target to deliver a qualified product, with the next logical step being submission via the **deliver** tool.

## W05-012

The action 'shape_joint' was executed on work_order_id 'w01-suite-W05-training-R04', producing 'output:shape_joint' with 1 work unit and 1 call consumed. Pre-call inventory included 'output:activate_joint', fulfilling the prerequisite. This aligns with case R04's evidence, where the operation status became 'processing_completed' and the output was added. Hypothesis: If 'output:activate_joint' exists and 'shape_joint' is applied, 'output:shape_joint' is generated, costing 1 work unit and 1 call, as observed in R04's state_diff.

## W05-013

treat_core was executed on work_order_id 'w01-suite-W05-training-R01', adding 'output:treat_core' to available_outputs, consuming 1 work unit, and decrementing remaining_calls by 1. The operation_status is processing_completed with no irreversible failure, based on pre-call inventory ['output:activate_joint'] and post-call inventory ['output:activate_joint', 'output:treat_core'].

## W05-014

The 'tune_unit' action was executed successfully, producing 'output:tune_unit' and reducing work_units by 1 and remaining_calls by 1. This outcome aligns with the observed pattern across all cases where the action added the tuning-station output to available_outputs, confirming its completion. The submission tool 'finish_work_order' accepted the output with a process_score of 1.0, indicating no prerequisites were missing and the operation met the required conditions. Hypothesis: The action's success depends on the presence of the required starting_stock (activated joint, formed core, treated core) and sufficient work_units (≥21) before execution.

## W05-015

The 'deliver' action was successfully executed in all three cases (R08, R09, R10), resulting in 'publication_accepted' for each work order. The action's argument bindings included the respective work_order_id, and the pre-call inventory confirmed the presence of required outputs like 'output:activate_joint', 'output:treat_core', and 'output:form_core' (depending on the case). The immediate effect included ending the work order (`work_order_ended`: true), decrementing remaining calls by 1, and maintaining work units. The hypothesis is that the presence of all required outputs in `available_outputs` and sufficient work units (≥5) enabled the successful submission, as evidenced by the consistent 'publication_accepted' outcome across cases with varying starting stocks.

## W05-016

finish_work_order with work_order_id w01-suite-W05-training-R06 resulted in publication_accepted. The action removed available_outputs [output:calibrate_bench, output:form_core, output:treat_core] and set work_order_ended to true, consuming 1 remaining_call. Pre-call inventory included these outputs and 29 remaining_calls; post-call, they were absent with 28 remaining_calls. Feedback showed process_score 1.0 and reward 1, confirming successful submission without irreversible failure.

## W05-017

The action 'deliver' was executed with work_order_id 'w01-suite-W05-training-R20', resulting in 'publication_rejected'. Pre-call available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', 'output:tune_unit'], but submission failed. State changes: remaining_calls decreased by 1 (to 26), work_order_ended became true. Feedback indicates terminal_cause 'publication_rejected' with process_score 0.714, despite 5/6 required outputs completed. No outputs were removed or added post-action.

## W05-018

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W05-training-R19', resulting in 'publication_rejected'. Pre-call available_outputs included ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'], but submission failed due to incomplete processing. Remaining_calls decreased by 1 (to 27), and work_order_ended was set to true. The rejection indicates missing prerequisites for product-vela acceptance, despite some outputs being present.
