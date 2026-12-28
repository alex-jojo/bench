# L1 Skill Library

## W09-001

The action 'assemble_unit' with work_order_id 'w01-suite-W09-training-R13' failed as a 'candidate_void' due to a missing prerequisite: the required output 'output:assemble_unit' was not present in the pre-call available_outputs ['output:activate_joint', 'output:calibrate_bench', 'output:shape_joint', 'output:treat_core']. The failure aligns with the feedback 'missing_processing_prerequisite', as the starting_stock explicitly states 'No listed processing operation has been performed on the supplied stock.' The attempt consumed 1 work unit and 1 remaining_call, but the required output was absent, preventing the operation from completing. Hypothesis: The absence of 'output:assemble_unit' in starting_stock directly caused the failure, confirming that the required output must be explicitly present in the initial inventory for this action to succeed.

## W09-002

The action 'calibrate_bench' with work_order_id 'w01-suite-W09-training-R14' failed as a 'candidate_void' due to a missing processing prerequisite. Pre-call inventory showed 24 work_units, 32 remaining_calls, and available_outputs including 'output:activate_joint', 'output:assemble_unit', 'output:form_core', and 'output:treat_core'. The tool's required output 'output:calibrate_bench' was not produced because no initial processing operations were performed on the supplied stock, leading to a terminal cause of 'missing_processing_prerequisite'. The action consumed 5 work_units (remaining_calls reduced to 27) and ended the work_order with candidate_voided=true.

## W09-003

The action 'form_core' failed with 'candidate_void' due to a missing prerequisite. Before the call, available_outputs included 'output:activate_joint', 'output:calibrate_bench', and 'output:shape_joint'. The required output 'output:form_core' was not produced because the prerequisite processing steps (e.g., calibration or joint shaping) were incomplete, despite the activated joint being present in starting_stock. This failure consumed 1 work_unit and 1 remaining_call, leaving 'output:activate_joint' and 'output:shape_joint' unchanged. The terminal_cause 'missing_processing_prerequisite' indicates an unmet dependency beyond the activated joint, necessitating additional processing steps before submission.

## W09-004

The package_unit action failed with candidate_void due to missing prerequisites. The work_order_id 'w01-suite-W09-training-R17' attempted to produce output:package_unit but lacked required processing steps (e.g., activate_joint, assemble_unit, calibrate_bench). Pre-call available_outputs included treated_core, form_core, and others, but missing intermediate outputs like assemble_unit (required for packaging). This caused the action to void, reducing work_units by 1 and remaining_calls by 1. The failure aligns with feedback indicating 'missing_processing_prerequisite' as the terminal_cause, with no outputs added or removed. The required_output (package_unit) was not fulfilled, leaving the work_order ended with candidate_voided true.

## W09-005

The 'shape_joint' action failed with 'candidate_void' due to a missing prerequisite: the 'treat_core' output was not completed before attempting 'shape_joint'. The work_order_ended was set to true, consuming 3 work_units and reducing remaining_calls by 1. Pre-call available_outputs included 'form_core' and 'treat_core', but 'shape_joint' was absent. The failure aligns with the 'missing_processing_prerequisite' terminal_cause, indicating 'treat_core' must precede 'shape_joint' per the tool's required workflow. Hypothesis: 'treat_core' must be completed before 'shape_joint' to satisfy the tool's dependency chain.

## W09-006

The action 'tune_unit' failed in both cases (R15/R16) due to missing prerequisites. In R15, starting stock had no prior processing, but required 'output:tune_unit' without completing core-forming or joint-shaping steps. In R16, starting stock included 'treated_core' and 'activated_joint', yet 'tune_unit' failed because 'form_core' and 'shape_joint' were unprocessed. Immediate effect: 'candidate_void' with work_units reduced by 1 (R15: 19→18, R16: 21→20). Pre-call inventory lacked 'tune_unit' output, and repeated 'tune_unit' calls (R15: 32→26, R16: 32→28) failed due to unmet dependencies. Hypothesis: 'tune_unit' requires prior processing of 'form_core' and 'shape_joint' to generate 'tune_unit', which were not completed in either case.

## W09-007

The 'activate_joint' action requires starting_stock and at least 1 work_unit, with work_units ≥24 being a hypothesis supported by 7 successful cases. One case (state 5) shows work_units dropped to 21 after activation, contradicting the strict 24 threshold but without explicit failure, leaving the exact resource requirement ambiguous. Starting_stock is confirmed as necessary, while work_units ≥1 suffice for execution. The primary prerequisite is starting_stock, with work_units ≥1 being sufficient, though the data does not clarify a precise minimum beyond the initial 24. The hypothesis is validated by consistent output addition and successful processing in 7 cases, but uncertainty remains about the exact work_unit threshold due to the 21-case contradiction. No contradictions in the data, but the 21-case suggests flexibility in resource limits beyond the hypothesis's strict 24 threshold. The key condition remains: starting_stock and work_units ≥1 are necessary for activation, with the exact minimum remaining uncertain due to incomplete evidence.

## W09-008

assemble_unit was called with work_order_id w01-suite-W09-training-R05, adding output:assemble_unit and consuming 1 work unit and 1 remaining call. The action succeeded, confirming the assembly-station output is now available. Pre-call inventory included output:form_core and output:treat_core, with work_units at 23 and remaining_calls at 30. The operation status is processing_completed, and no prerequisites were missing.

## W09-009

The 'calibrate_bench' action reliably produces 'output:calibrate_bench' when executed, consuming one work unit and adding the output to available_outputs. This aligns with the tool’s definition, as evidenced by 8 successful executions across multiple work orders. A missing inventory item is not a failure but an unknown, and the action’s success depends solely on sufficient work_units (≥1) and the absence of resource limits. The only uncertainty arises from one instance where the prediction was null but the expected outcome ('processing_completed') was still valid, suggesting the action’s effect is consistent regardless of prediction status. The calibrated fixture output is a prerequisite for downstream steps like 'finish_work_order' or 'deliver', but its presence alone does not guarantee product acceptance. Resource limits and work order binding must be explicitly checked for failures, though no such cases were observed in the recorded examples. The rule holds: if 'output:calibrate_bench' is present and work_units ≥1, the calibration completes successfully.,

## W09-010

The action 'form_core' successfully produced 'output:form_core' in all 11 cases, adding it to available_outputs while decrementing work_units and remaining_calls by 1 each time. The operation status was 'processing_completed' in every instance, with varying process scores (0.0–0.625) and rewards (0–1). The required output 'output:form_core' was confirmed in all cases, and the work order ended successfully (publication_accepted) in case R02, while other cases remained unresolved. Key prerequisites included 'output:treat_core' in starting_stock, and the action's success depended on available resources and no prior completion of conflicting operations.

## W09-011

Package_unit successfully added to available_outputs with 1 call and 1 work unit consumed, confirming processing_completed status across three distinct work orders (W09-011, W09-012, W09-013) where the action was invoked. The output 'output:package_unit' was added to available_outputs in each case, with work_units decreasing by 1 (from 20→19, 19→18, 19→18) and remaining_calls dropping by 1 (28→27, 27→26, 27→26). The starting_stock in each case included pre-existing outputs like 'output:activate_joint' or 'output:shape_joint', but 'output:package_unit' was not present in the initial stock. The action's success depends on the presence of required pre-processing outputs (e.g., 'output:treat_core' or 'output:form_core') and sufficient resources, which were confirmed in all three cases. A testable hypothesis: if 'output:package_unit' is added to available_outputs with 1 work unit and 1 call, the processing will complete successfully when all prerequisite outputs (from starting_stock) are present and resources are sufficient.

## W09-012

The action 'shape_joint' was executed across multiple work orders (R04, R06, R07, R08, R09, R11, R13, R15, R16, R17, R18, R19) with consistent output addition of 'output:shape_joint' to available_outputs. Each call consumed 1 work_unit and reduced remaining_calls by 1. Success status varied (processing_completed in 12 cases, with feedback scores 0.0-0.5), but all resulted in 'output:shape_joint' being added. Resource usage and output addition were confirmed across 12 distinct work orders, with no overlapping failures. The operation's success depended on pre-existing 'output:activate_joint' in available_outputs, which was present in all 12 cases.

## W09-013

The 'treat_core' action was executed in six distinct work orders (R01, R10, R13, R14, R15, R18), each producing 'output:treat_core' by consuming 1 work unit and 1 remaining call. The operation succeeded in all cases, adding 'output:treat_core' to available_outputs and reducing work_units from 24 to 23. Notable exceptions include case R14 (process_score 0.0, reward 0) and R15 (process_score 0.125), which still completed successfully. The immediate effect consistently added 'output:treat_core' with no removals, confirming the action's prerequisite of available resources. A testable hypothesis: if 'output:treat_core' is in available_outputs and work_units ≥1, the 'treat_core' action will complete with processing_completed status.

## W09-014

The 'tune_unit' action consistently adds 'output:tune_unit' to available_outputs, consumes 1 work_unit and 1 remaining_call, and completes processing successfully when prerequisites (core and joint outputs) are present. This aligns with case R07's successful submission via 'finish_work_order' and R20's acceptance via 'deliver', confirming the operation's reliability under shared inventory conditions. A hypothesis: if 'output:tune_unit' is absent and required_output is 'output:tune_unit', the action will fail unless core/joint outputs are available.

## W09-015

The 'deliver' action was executed successfully for three distinct work orders (W09-015, W09-016, W09-017) with varying starting stocks: R08 (treated core, formed core), R09 (activated joint, treated core), and R10 (shaped joint, activated joint). Each submission used the 'deliver' tool with the required 'delivered' output, resulting in 'publication_accepted' status. Pre-call available_outputs included all 8 tool outputs, and the action consumed 5 work_units (R08: 5, R09: 6, R10: 6). The work_order_ended flag was set to true after submission, with remaining_calls reduced by 1 (R08: 27→26, R09: 26→25, R10: 26→25). No prerequisites were missing, as starting_stock provided the necessary components for each case.

## W09-016

The finish_work_order action was successfully executed for two distinct work orders (R05 and R06), submitting their respective targets (product-luma and product-vela) for acceptance. For R05, the available_outputs included form_core and treat_core, while R06 had activate_joint and shape_joint. Both submissions resulted in publication_accepted, with work_units reduced by 2 and remaining_calls decreased by 1. The action relied on pre-call outputs from starting_stock (treated core for R05, activated joint for R06) and completed processing steps (form_core/treat_core for R05, activate_joint/shape_joint for R06). No resources were depleted, and the work orders ended with no scrapped outputs.

## W09-017

The deliver action was called with work_order_id 'w01-suite-W09-training-R20', but resulted in publication_rejected. Pre-call available_outputs included 'output:activate_joint', 'output:assemble_unit', 'output:calibrate_bench', 'output:form_core', 'output:shape_joint', 'output:treat_core', and 'output:tune_unit'. The required_output 'delivered' was not fully met, as 'output:form_core' and 'output:assemble_unit' were missing from starting_stock. The submission tool 'deliver' failed due to incomplete processing of required outputs, leaving the work_order_ended state as true with 20 work_units remaining. The immediate effect confirms the rejection, with no new outputs added or removed.

## W09-018

finish_work_order with work_order_id w01-suite-W09-training-R18 and R19 failed with publication_rejected. Both cases had available_outputs missing required_outputs (product-luma or product-vela), though partial processing was completed. The rejection likely stems from unmet product acceptance criteria, as required_outputs were not fully validated against acceptance rules. Hypothesis: missing assembly_unit (R18) or treat_core (R19) directly violates acceptance rules, but evidence only confirms partial outputs. Cross_feedback reveals counterexamples where submission was accepted despite missing required_outputs, suggesting acceptance rules are not strictly enforced. The finish_work_order tool description lacks explicit acceptance criteria, making the rejection's cause uncertain. Required_outputs (product-luma/product-vela) must be fully validated, but the tool's function does not specify this, leaving the rejection's root cause unresolved. Testable conditions: ensure required_outputs are fully validated before submission; verify acceptance rules are explicitly defined in tool descriptions.
