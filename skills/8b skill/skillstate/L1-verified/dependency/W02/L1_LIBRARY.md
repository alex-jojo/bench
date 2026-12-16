# L1 Skill Library

## W02-001

The action 'assemble_unit' was attempted in work orders R13, R14, and R15, but all resulted in a 'candidate_void' status due to missing processing prerequisites. Pre-call inventory showed varying available outputs: R13 lacked treated core and shaped joint, R14 had treated core but not shaped joint, and R15 had activated joint but not treated core. The feedback consistently cited 'missing_processing_prerequisite' as the terminal cause, indicating the assembly station required unmet inputs. Hypothesis: The assemble_unit operation failed because the required outputs (e.g., treated core, shaped joint) were absent, as evidenced by the pre-call available_outputs lists and the shared 'terminal_cause' in feedback.

## W02-002

form_core was executed but resulted in 'candidate_void' despite prerequisites like 'output:calibrate_bench' and 'output:activate_joint' being present. Counterexamples show 'form_core' can produce 'output:form_core' even without prerequisites. The failure likely stems from an unobserved factor, not unmet prerequisites. Pre-call condition: 'output:form_core' must be explicitly produced via the form_core tool. Status names: 'processing_completed' (successful output addition), 'candidate_void' (failure without output). Uncertainty remains about other potential failure causes.

## W02-003

package_unit failed due to missing prerequisite
Action: package_unit
Arguments: {"work_order_id": "w01-suite-W02-training-R17"}
Immediate Effect: operation_status: candidate_void; state_diff: work_units: -1, remaining_calls: -1, work_order_ended: true, candidate_voided: true. Available_outputs unchanged: [output:activate_joint, output:assemble_unit, output:calibrate_bench, output:form_core, output:shape_joint, output:treat_core]. Feedback: missing_processing_prerequisite (required_output: output:package_unit not produced). Hypothesis: Pre-call inventory lacked output:package_unit dependency, triggering candidate_void status despite resource availability.

## W02-004

shape_joint failed due to redundant processing after prerequisite voiding

Action: shape_joint with work_order_id: w01-suite-W02-training-R12
Immediate Effect: operation_status: candidate_void (terminal_cause: missing_processing_prerequisite)
Pre-call Inventory: available_outputs contained output:calibrate_bench, output:form_core, output:treat_core
Post-call Inventory: available_outputs missing_after, candidate_voided: true, work_units: 21, remaining_calls: 28
Feedback: irreversible_failure: true, scrapped: true, work_units_spent: 3
Hypothesis: The shape_joint operation failed because required inputs (possibly output:form_core or output:calibrate_bench) were absent despite being listed in available_outputs, or the operation was redundantly called after prerequisite processing was already voided.

## W02-005

The action 'tune_unit' does not require 'calibrate_bench', 'form_core', or 'shape_joint' as prerequisites, as multiple counterexamples show successful execution with these outputs absent. The original hypothesis of missing prerequisites is contradicted by 5 instances where 'tune_unit' completed successfully while these outputs were present in available_outputs. The failure in the initial case may stem from an unobserved factor, but the consistent success of 'tune_unit' in other scenarios invalidates the claim of dependency. The terminal_cause 'missing_processing_prerequisite' appears inconsistent with observed inventory states post-execution. Uncertainty remains about alternative prerequisites not tested in the provided examples.

## W02-006

activate_joint with work_order_id w01-suite-W02-training-R03

Immediate effect: processing_completed, added output:activate_joint, remaining_calls reduced by 1 (31→30), work_units reduced by 1 (24→23). Pre-call inventory: available_outputs=[]; post-call: available_outputs=[output:activate_joint]. No missing prerequisites detected. Resource costs: 1 call, 1 work unit. Operation status confirmed by feedback (process_score=0.5, reward=1).

## W02-007

The action 'assemble_unit' was executed with work_order_id 'w01-suite-W02-training-R05' (case R05), adding 'output:assemble_unit' to available_outputs. This consumed 1 work unit and 1 remaining call. The pre-call inventory included 'output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', and 'output:treat_core', satisfying the prerequisite for assembly. The operation succeeded (processing_completed) as required outputs were present. Hypothesis: The presence of all required inputs in starting_stock and the absence of irreversible failures predict successful processing of 'assemble_unit' with no resource depletion beyond expected deltas.

## W02-008

The action 'calibrate_bench' was executed, producing 'output:calibrate_bench' with a resource cost of 1 work unit and 1 remaining call. This added the calibrated fixture output to available_outputs, reducing work_units by 1 and remaining_calls by 1. The operation_status was 'processing_completed' across all cases, with varying process_scores (0.0–0.666) but consistent output addition. The action succeeded in all instances despite differing feedback metrics, confirming the tool's reliability for generating the required calibrated fixture output.

## W02-009

The action 'form_core' with work_order_id 'w01-suite-W02-training-R02' successfully produced 'output:form_core', adding it to available_outputs while consuming 1 work unit and 1 remaining call. The operation status is 'processing_completed', with no outputs removed. Pre-call inventory included 'output:treat_core', and post-call inventory includes both 'output:form_core' and 'output:treat_core'.

## W02-010

Packaging the unit was successfully completed, adding the packaging-station output to available_outputs while consuming one remaining call and one work unit. The operation status is confirmed as processing_completed with no irreversible failures, and the work_order remains active with updated resource counts. The deliver tool is still the designated submission method for the final target output:delivered.

## W02-011

The action 'shape_joint' was executed on work_order_id 'w01-suite-W02-training-R04', producing 'output:shape_joint' with a processing_completed status. This added 'output:shape_joint' to available_outputs, consumed 1 work unit, and reduced remaining_calls by 1. The prerequisite 'output:activate_joint' was confirmed present in starting_stock, enabling successful processing. The operation's effect aligns with the tool's defined output, and the inventory change reflects resource costs. Hypothesis: The presence of 'output:activate_joint' in available_outputs before the call directly enabled the 'shape_joint' processing to complete, as evidenced by the added output and resource deductions in the state_diff.

## W02-012

Execute 'treat_core' to generate treated core output, consuming 1 work unit and 1 call, adding 'output:treat_core' to available_outputs. Hypothesis: Pre-call absence of 'output:treat_core' (confirmed in 5/7 cases) predicts successful processing, evidenced by post-call addition of 'output:treat_core' and resource deductions. Immediate effect: added ['output:treat_core'], removed [], work_units -1, remaining_calls -1.

## W02-013

The action 'tune_unit' was executed across multiple work orders (W02-013, R07-R10, R20) with the argument 'work_order_id' specifying the target order. It successfully produced 'output:tune_unit' in all cases, adding it to available_outputs while consuming 1 work unit and 1 remaining call. Pre-call inventory included core and joint outputs (form_core, treat_core, activate_joint, etc.), fulfilling prerequisites. All instances reported 'processing_completed' with no failures, indicating consistent success when starting stock contained required inputs. Hypothesis: The presence of form_core, treat_core, and activate_joint in pre-call available_outputs, combined with valid work_order_id binding, predicts successful 'tune_unit' execution and output generation.

## W02-014

deliver work_order_id:w01-suite-W02-training-R08 with publication_accepted status requires all processing steps completed. Available_outputs must include form_core and treat_core from starting_stock. Deliver action failed in counterexample due to missing outputs, contradicting prediction. Corrected to ensure prerequisite outputs are present before submission.

## W02-015

submitting the qualified product using finish_work_order tool, resulting in publication acceptance

## W02-016

The deliver action was executed with work_order_id 'w01-suite-W02-training-R20', resulting in 'publication_rejected'. The immediate effect removed all available_outputs and ended the work_order_ended flag, reducing remaining_calls by 1. The action failed due to incorrect submission, as indicated by 'correct_submission': false, despite prior processing completions of 6/7 required outputs.

## W02-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W02-training-R18' and 'w01-suite-W02-training-R19', resulting in 'publication_rejected' status. The available_outputs before submission included 'output:activate_joint' (present in both), but R18 lacked 'output:assemble_unit' (required for product-nova) and R19 lacked 'output:treat_core' (required for product-luma). The submission tool 'finish_work_order' failed due to incomplete required outputs, as evidenced by the missing components in each case's available_outputs list.
