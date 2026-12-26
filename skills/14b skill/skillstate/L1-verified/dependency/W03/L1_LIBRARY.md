# L1 Skill Library

## W03-001

The action `assemble_unit` fails with `candidate_void` when `output:form_core` and `output:shape_joint` are absent, as shown in cases where neither (R13) or only one (R14) was present. Success occurred when both were available, confirming their necessity. The failure stems solely from unmet dependencies, not resource limits or repeated processing. Submission via `finish_work_order` was not attempted, as the operation was scrapped. The revised rule identifies these two outputs as critical prerequisites, leaving uncertainty about potential additional dependencies not observed in the data.

## W03-002

The action `form_core` was attempted with work_order_id `w01-suite-W03-training-R11`, but failed with **candidate_void** due to a **missing_processing_prerequisite**. Pre-call inventory included `output:activate_joint`, `output:calibrate_bench`, `output:shape_joint`, and `output:tune_unit`, but no input required by `form_core` (which produces `output:form_core`) was confirmed present. The operation consumed 1 work unit and 1 remaining call, ending the work order. The failure suggests `form_core` requires an unmet prerequisite (e.g., a treated core or shaped joint) not listed in available_outputs. **Hypothesis**: The `form_core` tool requires an input (e.g., `output:treat_core`) that was absent from the initial stock, leading to irreversible failure.

## W03-003

The action 'package_unit' failed in both cases due to missing prerequisites. In R16, the required 'assemble_unit' output was absent from available_outputs, while in R17, 'tune_unit' was missing. The immediate effect was 'candidate_void', with work_units and remaining_calls decremented, and work_order_ended set to true. The hypothesis is that 'package_unit' requires both 'assemble_unit' and 'tune_unit' as prerequisites, which were unmet in each case, leading to irreversible failure despite other available outputs.

## W03-004

The action `shape_joint` was attempted with work_order_id `w01-suite-W03-training-R12`, but it failed with status `candidate_void` due to a missing processing prerequisite. Before the call, available_outputs included `output:calibrate_bench`, `output:form_core`, `output:treat_core`, and `output:tune_unit`, but none of these were required for `shape_joint`, which demands no listed inputs. However, the starting_stock indicated no prior processing, and the operation’s failure was attributed to missing prerequisites, possibly unmet dependencies or unavailability of implicit inputs. The immediate effect removed all available_outputs, consumed 1 work unit, and ended the work_order. No outputs were added, and the operation was marked as irreversible. The hypothesis: the failure stemmed from unmet prerequisites, such as unavailability of implicit inputs or unfulfilled dependencies, despite the tool requiring no explicit inputs.

## W03-005

The 'tune_unit' failure with 'candidate_void' likely stemmed from unspecified prerequisites. While some examples suggest 'output:form_core' or 'output:shape_joint' might be required, others show 'tune_unit' succeeded without them, contradicting necessity. The tool's description lacks explicit input requirements, making dependencies unverifiable. Counterexamples demonstrate inconsistent outcomes: 'tune_unit' sometimes produced output despite missing 'form_core' or 'shape_joint', and vice versa. Thus, no definitive prerequisite conditions can be established from the data. The failure remains uncertain due to undefined dependencies and conflicting observations.

## W03-006

The action **activate_joint** was executed with the argument `work_order_id` set to the initial work order ID. This operation successfully produced the output `output:activate_joint`, adding it to the available outputs. The immediate effect included a decrease in remaining calls by 1 and a reduction of 1 work unit. The operation status was **processing_completed**, confirming no failures. Prerequisites were met as no prior `output:activate_joint` existed in the starting stock, and the tool's requirements were satisfied. The hypothesis is that calling `activate_joint` with a valid work order ID and sufficient resources will always add `output:activate_joint`, decrement work units and remaining calls by 1, and succeed unless resources are depleted or the operation is repeated.

## W03-007

Executing the `assemble_unit` action successfully generates the `output:assemble_unit` when the workpiece is available and no prior processing conflicts exist. Prerequisites include the workpiece being in a state compatible with assembly (no prior conflicting operations). The immediate effect adds `output:assemble_unit` to available outputs, reduces remaining calls by 1, and consumes 1 work unit. All cases confirm this outcome regardless of starting_stock variations, suggesting the action depends only on the workpiece's readiness and not on specific pre-existing outputs. Hypothesis: `assemble_unit` succeeds if the workpiece is unaltered and no prior assembly has been performed, as evidenced by consistent output addition and resource deductions across cases.

## W03-008

The action `calibrate_bench` was executed with `work_order_id` from opening, producing `output:calibrate_bench` (added to available_outputs). It consumed 1 work unit and 1 remaining call. Submission used `finish_work_order` in most cases (e.g., R06, R11–R17) or `deliver` in R20. Pre-call inventory included starting_stock (e.g., no prior processing in R06, existing outputs in others). Immediate effect: `processing_completed` with `output:calibrate_bench` added, work_units decreased by 1, remaining_calls decreased by 1. No failures; prerequisites (e.g., no conflicting outputs) were met in all cases.

## W03-009

The `form_core` action produces `output:form_core` when `output:treat_core` is present in starting_stock, as seen in 8 consistent cases. One contradicted case (R20) and one unknown (R09) suggest uncertainty about whether other outputs can substitute. Resource costs are 1 work unit and 1 call per execution. The action succeeds if `output:treat_core` is available, but exceptions remain unexplained. Inventory checks show `output:form_core` is added, while `work_units` and `remaining_calls` decrease by 1. No counterexamples confirm alternative prerequisites. The hypothesis holds for most cases but requires further validation for unobserved scenarios.

## W03-010

```json
{
  "skill": "The action \"package_unit\" was executed with work_order_id \"w01-suite-W03-training-R08\". The immediate effect was processing_completion, adding \"output:package_unit\" to available_outputs. Resource costs: remaining_calls decreased by 1 (from 28 to 27), work_units decreased by 1 (from 20 to 19). Prerequisites: The operation succeeded because required inputs (e.g., \"output:form_core\", \"output:treat_core\", \"output:calibrate_bench\") were already present in starting_stock or available_outputs. No missing inputs or repeated operations were recorded. The hypothesis: The presence of \"output:form_core\", \"output:treat_core\", and \"output:calibrate_bench\" in available_outputs before the call enabled \"package_unit\" to succeed with processing_completed status.
}
```

## W03-011

The action `shape_joint` was executed across multiple work orders, consistently producing `output:shape_joint` and reducing `remaining_calls` and `work_units` by 1 each. Prerequisites included the presence of `output:activate_joint` in some cases (e.g., R04, R09) but not others (e.g., R05, R10), suggesting it is not universally required. The operation succeeded in all cases, adding `output:shape_joint` to `available_outputs` without failure. Resource costs were consistent: 1 work unit and 1 call per execution. The hypothesis is that `shape_joint` requires no specific prerequisites beyond the base workpiece, as its success varied independently of `output:activate_joint` presence, and its output was added regardless of prior state. The observed effect aligns with the tool's description of producing `output:shape_joint` without explicit input dependencies.

## W03-012

The action `treat_core` with argument `work_order_id` produces `output:treat_core` by adding it to `available_outputs`, deducting 1 `work_unit` and 1 `remaining_call`. Prerequisites include an active work order with sufficient resources. Immediate effects confirm processing completion, but acceptance depends on subsequent steps (e.g., `finish_work_order` or `deliver`). Hypothesis: `treat_core` succeeds if `work_units` ≥ 1 and `remaining_calls` ≥ 1, regardless of prior outputs, but acceptance requires meeting the work order's `required_output` (e.g., `product-luma` or `delivered`).

## W03-013

Executing the `tune_unit` operation successfully produces `output:tune_unit` when the starting stock includes prerequisites like `output:calibrate_bench` (as in R07) or other pre-existing outputs (e.g., `output:treat_core` in R08). The immediate effect is adding `output:tune_unit` to available outputs, consuming 1 work unit, and decrementing remaining calls by 1. Cases where `tune_unit` succeeded (e.g., R07, R08, R16) share the presence of `output:calibrate_bench` or other starting materials, while cases with missing prerequisites (e.g., R11, R12) still allowed `tune_unit` execution, suggesting it may not require additional inputs beyond what is already present. The hypothesis: `tune_unit` can be applied when its required inputs (e.g., `output:calibrate_bench`) are in the starting stock or available outputs, yielding `output:tune_unit` without needing prior processing steps.

## W03-014

The **deliver** action succeeded when all required outputs (treated core, formed core, calibrated fixture) were present in *available_outputs*, confirmed by starting_stock and prior processing, aligning with the target 'Produce and deliver one qualified product.' However, the counterexample shows that even with all listed outputs present, delivery could fail if the required_output didn't match the product's acceptance rules. Thus, the critical condition is the exact presence of outputs specified in the product's acceptance rule, not merely all available outputs. Uncertainty remains about whether all listed outputs are strictly necessary or if subsets suffice, as the counterexample lacks explicit required_output details.

## W03-015

The action 'finish_work_order' succeeds only when the target product's required_output is explicitly present in available_outputs at submission. Evidence confirms this for 'product-solis' (rejected when required_output was absent) but remains uncertain for 'product-luma' due to unspecified acceptance rules. No resource limits or inventory conflicts were reported as barriers. Required_output must be explicitly satisfied, while other outputs (e.g., 'output:activate_joint') are irrelevant unless mandated by acceptance rules. Cases with unspecified rules (e.g., 'product-luma') cannot confirm compliance, leaving their outcomes unverified.

## W03-016

Identify missing prerequisites for delivery acceptance by correlating available outputs with required product components. The 'deliver' action failed due to missing 'assemble_unit' and 'package_unit' outputs, as these were absent in the failed case but present in the accepted counterexample. This confirms their necessity for delivery. Other outputs like 'calibrate_bench' and 'treat_core' were present in both cases, ruling them out. The required_output 'delivered' depends on completing assembly and packaging, which were unfulfilled in the initial attempt. Resource limits (work_units: 18, remaining_calls: 26) did not block the action, but incomplete processing did. The hypothesis that missing 'assemble_unit' and 'package_unit' caused rejection is supported by the counterexample, where their presence enabled acceptance. No other conditions are contradicted.

## W03-017

The action `finish_work_order` was attempted with the required_output `product-solis` (case R18) and `product-luma` (case R19), but both resulted in `publication_rejected`. Prerequisites for submission included the presence of all outputs in the acceptance rule for the target product. However, the available_outputs before submission lacked critical components like `output:assemble_unit` or `output:package_unit`, which are likely required for product qualification. The immediate effect was no new outputs added, and the work_order_ended status was set. Resource costs were minimal (work_units unchanged), but the submission failed due to incomplete processing. Hypothesis: The required_output could not be accepted because the acceptance rule demanded unmet outputs (e.g., assembly or packaging steps) that were never completed.
