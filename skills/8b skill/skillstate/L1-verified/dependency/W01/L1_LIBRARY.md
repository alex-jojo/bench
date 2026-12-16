# L1 Skill Library

## W01-001

Analyze the failure of 'assemble_unit' due to missing prerequisites. The action 'assemble_unit' was attempted on work_order_id 'w01-suite-W01-training-R13' and 'w01-suite-W01-training-R14', both resulting in 'candidate_void' status. Pre-call inventory lacked required outputs like 'output:form_core' (R13) or 'output:shape_joint' (R14), despite 'output:treat_core' being present in R14. The operation consumed 5 (R13) or 4 (R14) work_units and reduced remaining_calls by 1. Feedback indicates 'missing_processing_prerequisite' as the terminal_cause, with process_scores of 0.5 and 0.4 respectively. Hypothesis: 'assemble_unit' requires 'output:form_core' or 'output:shape_joint' (depending on case) as prerequisites, absent in pre-call inventory.

## W01-002

The action 'form_core' succeeds when specific inputs (e.g., 'output:treat_core') are present, contradicting the original claim of a missing prerequisite. Counterexamples show 'output:form_core' was added after execution, proving successful processing. The terminal_cause 'missing_processing_prerequisite' is invalid; the action completed with available_outputs updated. The prerequisite is the presence of required inputs, not the absence of 'output:form_core'. The original failure stemmed from missing inputs, not output absence. The skill is that 'form_core' requires specific inputs to produce its output, not the opposite.

## W01-003

package_unit failed due to missing prerequisites, resulting in a candidate_void status. The action was attempted with work_order_id 'w01-suite-W01-training-R17', but the required output 'output:package_unit' could not be produced because earlier processing steps were incomplete. The available_outputs before the call included 'output:form_core' and 'output:treat_core' (from starting_stock), but critical dependencies like 'output:assemble_unit' or 'output:calibrate_bench' may have been unmet. The operation consumed 1 work unit and 1 call, leaving 19 work_units and 27 remaining_calls. The terminal_cause indicated 'missing_processing_prerequisite', confirming the failure was due to unfulfilled dependencies rather than resource depletion or repeated operations.

## W01-004

The action 'shape_joint' was executed successfully in scenarios with and without 'form_core', contradicting its necessity as a prerequisite. While 'form_core' presence in most cases refutes its requirement, one uncertain case lacked it without consistent failure, leaving ambiguity about the exact failure condition. The action's success is not reliably tied to 'form_core' presence, making its necessity uncertain. No definitive prerequisite relationship is established between 'shape_joint' and 'form_core' based on observed outcomes.

## W01-005

The 'tune_unit' action was attempted on work_order_id 'w01-suite-W01-training-R15' and 'w01-suite-W01-training-R16', resulting in a 'candidate_void' status due to missing processing prerequisites. Before the call, available_outputs included ['output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core'] (for R15) and ['output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core'] (for R16). The operation failed with 'terminal_cause': 'missing_processing_prerequisite', consuming 1 call and 1 work unit, leaving work_units at 18 (R15) and 20 (R16). No outputs were added, and the work_order_ended flag was set to true. The prerequisite likely involved unmet dependencies not listed in starting_stock, such as intermediate steps like 'assemble_unit' or 'package_unit' not being completed before 'tune_unit'.

## W01-006

activate_joint was executed, producing output:activate_joint. The action consumed 1 work unit and 1 remaining call. Available_outputs now include 'output:activate_joint', while 'output:form_core' and 'output:treat_core' persist. The operation_status is 'processing_completed', with no failures recorded. Resource deductions align with expected costs for this task.

## W01-007

The action 'assemble_unit' consumes 3 work units and 3 calls, not 1 each, as evidenced by counterexamples where work_units decreased by 3 or 4 and remaining_calls dropped by 3–4. This contradicts the original claim of 1 work unit and 1 call. The tool consistently produces 'output:assemble_unit' but requires more resources than stated. The discrepancies in resource deltas across cases (e.g., 3 vs. 4 units) indicate variability, but the core error remains the overstatement of consumption. No prerequisites beyond the tool's defined inputs are necessary, as starting_stock varies but the action succeeds when executed. The revised rule aligns with observed resource changes in all cases, including the two counterexamples, by adjusting the work unit and call consumption values.

## W01-008

The action 'calibrate_bench' produces 'output:calibrate_bench' with 'processing_completed' status when called with ≥1 work_units and ≥1 remaining_calls, adding the output to available_outputs. This holds in 11/12 cases, consistently requiring sufficient resources. Uncertainty remains about 2 cases with null predictions, possibly due to unobserved inventory changes or missing prerequisites not captured in examples. No other inputs are required, as starting_stock varies across cases.

## W01-009

The action 'form_core' requires 'output:treat_core' in available_outputs to execute successfully, producing 'output:form_core' and consuming 1 work unit. Without 'output:treat_core', the operation fails with 'candidate_void' status. The counterexample confirms this dependency, while consistent cases show 'processing_completed' when 'output:treat_core' is present. Uncertainty remains about other potential prerequisites not observed in the data.

## W01-010

The action 'package_unit' was executed with work_order_id 'w01-suite-W01-training-R08'. It added 'output:package_unit' to available_outputs, consumed 1 remaining_call and 1 work_unit. The operation succeeded (processing_completed) with a process_score of 0.833. Prerequisites included the presence of 'output:package_unit' (not listed in starting_stock, implying prior unrecorded processing). The submission_tool 'deliver' remains untriggered, as the required_output 'delivered' is not yet achieved. Inventory now includes 'output:package_unit' alongside existing outputs like 'output:treat_core' and 'output:form_core', but missing intermediate steps like 'assemble_unit' and 'calibrate_bench' suggest incomplete processing for full product qualification.

## W01-011

The action 'shape_joint' requires the 'output:activate_joint' prerequisite to execute successfully. Success occurs when 'output:activate_joint' is present, work_units ≥1, and remaining_calls ≥1, producing 'output:shape_joint' with process_score 0.5 and reward 1. Failure (candidate_void) occurs when 'output:activate_joint' is absent or resources are insufficient. Uncertainty remains about alternative prerequisites or resource limits beyond direct dependencies. The operation consumes 1 work unit and adds 'output:shape_joint' to available_outputs upon success. Cross-examination shows 11 consistent successes and 3 failures, with no counterexamples contradicting the necessity of 'output:activate_joint'.

## W01-012

Process the core-treatment station to produce the treated core output, consuming 1 work unit and 1 call, while adding 'output:treat_core' to available_outputs. This action is confirmed across multiple work orders (R01, R10, R13, R15, R18, R19, R20) with consistent resource deductions and output addition, indicating a reliable prerequisite for subsequent assembly or delivery steps.

## W01-013

tune_unit consumed 5 work units (24→19) instead of 1, contradicting the hypothesis. Prerequisites treated core, formed core, and activated joint were present in starting stock. The claimed sufficiency of 1 unit was invalid, as work unit reduction matched 24→19. Cross-feedback confirms the actual consumption and invalidates the prior claim of 1 unit usage. The revised rule states that tune_unit requires these three outputs and sufficient work units to cover the observed 5-unit consumption, with no missing prerequisites in the valid cases. However, two counterexamples show inconsistent work unit reductions (3 and 5 units), indicating uncertainty in consumption patterns across scenarios with identical prerequisites but varying resource outcomes. The skill now reflects the observed 5-unit consumption as the valid baseline, with unresolved discrepancies in cases where the reduction did not align with this pattern.

## W01-014

The deliver action was executed with work_order_id 'w01-suite-W01-training-R08', resulting in publication_accepted. This action removed 'output:assemble_unit', 'output:calibrate_bench', 'output:package_unit', and 'output:tune_unit' from available_outputs, decremented remaining_calls by 1, and set work_order_ended to true. The submission tool 'deliver' confirmed all required outputs (treated_core, formed_core, activate_joint) were present in starting_stock, and the product met delivery acceptance criteria with 5/5 new_required_outputs_completed. No work units were spent on this final step.

## W01-015

The action 'finish_work_order' was executed using the submission tool 'finish_work_order' on work orders ending in 'publication_accepted'. The immediate effect included transitioning the work_order_ended state to true, reducing remaining_calls by 1, and maintaining work_units at 20/18/17/18. The available_outputs prior to submission included 'output:activate_joint', 'output:assemble_unit', 'output:form_core', 'output:shape_joint', 'output:treat_core', and optionally 'output:calibrate_bench'/'output:tune_unit', satisfying the required_output 'product-luma'/'product-nova' prerequisites. The operation_status 'publication_accepted' confirmed successful delivery acceptance without resource depletion or prerequisite failures.

## W01-016

The deliver action's publication_rejected outcome contradicts the hypothesis that missing outputs caused failure. The cross_feedback counterexample shows a similar deliver action succeeded with all required outputs, proving the original hypothesis is invalid. The rejection must stem from an unlisted factor, as the available outputs in the original case (6/7 completed) align with the counterexample's success criteria. The discrepancy indicates an unknown external condition, not missing prerequisites, since the same outputs were sufficient in a parallel case. The skill remains uncertain about the exact cause but confirms the original hypothesis is refuted by direct evidence.

## W01-017

The action 'finish_work_order' was executed with work_order_id 'w01-suite-W01-training-R18' and 'w01-suite-W01-training-R19', resulting in 'publication_rejected' status. Available outputs before submission included 'output:activate_joint', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core' (for R18) and additional 'output:assemble_unit' (for R19). The rejection indicates missing prerequisites for the required_output ('product-luma' or 'product-nova'), as the necessary processing steps (e.g., assemble_unit, tune_unit) were not completed. Hypothesis: The submission failed due to incomplete processing chains, as the required outputs for product qualification were absent from available_outputs, despite the activated joint being present.
