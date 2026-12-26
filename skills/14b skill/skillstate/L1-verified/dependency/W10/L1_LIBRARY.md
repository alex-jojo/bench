# L1 Skill Library

## W10-001

The action `assemble_unit` was executed with work_order_id `w01-suite-W10-training-R13`, but failed due to a missing prerequisite. The immediate effect was `candidate_void`, ending the work order. Pre-call inventory included `output:activate_joint`, `output:shape_joint`, and `output:treat_core`, but none were required for `assemble_unit`. The operation consumed 1 work unit and 1 remaining call, leaving `work_units` at 20 and `remaining_calls` at 28. The failure likely stemmed from unmet prerequisites, as starting_stock indicated no prior processing. Hypothesis: `assemble_unit` requires unfulfilled pre-processing steps (e.g., `form_core` or `treat_core`), which were absent in the initial stock.

## W10-002

Identify missing prerequisites for calibrate_bench: The action 'calibrate_bench' failed when 'output:form_core' was absent (R14/R15) but succeeded when it was present, confirming 'output:form_core' as a required prerequisite. Counterexamples show success with 'output:form_core' available, while failures align with its absence. Other outputs (e.g., 'output:treat_core') are insufficient alone. Uncertainty remains about potential additional prerequisites beyond 'output:form_core'. The condition is supported by direct evidence of presence/absence correlating with success/failure, but no further dependencies are confirmed.

## W10-003

The action `form_core` was attempted with work_order_id `w01-suite-W10-training-R11`, targeting required output `output:form_core`. The immediate effect was `candidate_void` due to a missing processing prerequisite, as indicated by the feedback's terminal_cause `missing_processing_prerequisite`. Before the call, available_outputs included `output:activate_joint` and `output:shape_joint`, but the operation failed, likely due to an unmet prerequisite not explicitly listed in the tool's inputs (e.g., missing `output:calibrate_bench`). Resource costs included a decrease of 1 work_unit and 1 remaining_call. The workpiece was scrapped, and the operation_status became `candidate_void`.

## W10-004

The action `package_unit` was called with work_order_id `w01-suite-W10-training-R17`, but it failed with `candidate_void` due to missing prerequisites. Before the call, available_outputs included `output:form_core` and `output:treat_core` (per starting_stock), but the packaging station likely required additional processed components (e.g., `output:assemble_unit` or `output:tune_unit`) not present. The immediate effect removed all available_outputs, consumed 1 work unit, and ended the work order. The failure stems from incomplete processing prerequisites, as indicated by `terminal_cause: missing_processing_prerequisite` in feedback. No outputs were added; all prior available_outputs were erased, confirming the operation’s irreversibility.

## W10-005

The action `shape_joint` was attempted with work_order_id `w01-suite-W10-training-R12`, but it failed with status `candidate_void` due to a missing processing prerequisite. The pre-call inventory included `output:assemble_unit`, `output:form_core`, and `output:treat_core`, but the operation required an unmet prerequisite, likely an input not explicitly listed in the tool's description. This caused the work_order_ended to become `true`, work_units to decrease by 1, and remaining_calls to drop by 1. The failure scrubbed the workpiece, and `output:assemble_unit` was removed from available_outputs, leaving `output:form_core` and `output:treat_core` intact. No submission was made, and the required_output `output:shape_joint` was not produced.

## W10-006

The action 'tune_unit' requires 'assemble_unit' or 'form_core' to succeed. Counterexamples show 'tune_unit' succeeded when these outputs were present, contradicting claims of missing prerequisites. The original failure likely stemmed from absent 'assemble_unit' or 'form_core', but the revised rule confirms their presence as necessary. Uncertainty remains about whether both or either is sufficient, as counterexamples do not clarify this distinction.

## W10-007

```json
{
  "action": "activate_joint",
  "prerequisites": {
    "available_outputs": "empty or contains no conflicting items",
    "work_units": ">=1",
    "remaining_calls": ">=1"
  },
  "immediate_effect": {
    "added_outputs": ["output:activate_joint"],
    "resource_changes": {
      "work_units": "decrement by 1",
      "remaining_calls": "decrement by 1"
    },
    "operation_status": "processing_completed"
  },
  "hypothesis": "Activating the joint produces 'output:activate_joint' when sufficient work_units and remaining_calls are available, regardless of prior processing. The action consumes 1 work unit and 1 call, and succeeds if no prerequisites are missing."
}
```

## W10-008

The action 'assemble_unit' was executed across multiple cases, consistently producing 'output:assemble_unit' upon completion. Prerequisites included existing outputs like 'output:form_core' or 'output:treat_core' in starting_stock, which were confirmed in pre-call inventory. Immediate effects added 'output:assemble_unit' to available_outputs, reduced work_units by 1, and decremented remaining_calls by 1. Operation status was 'processing_completed' in all cases, with no failures reported. The hypothesis: 'assemble_unit' succeeds when required starting_stock (e.g., 'form_core' or 'treat_core') is present, and its output is added to available_outputs, consuming 1 work unit and 1 call.

## W10-009

```json
{
  "action": "calibrate_bench",
  "arguments": {"work_order_id": "<opening.initial.work_order_id>"},
  "immediate_effect": {
    "operation_status": "processing_completed",
    "added": ["output:calibrate_bench"],
    "removed": [],
    "resource_changes": {
      "work_units": -1,
      "remaining_calls": -1
    }
  },
  "prerequisites": {
    "work_order_id": "<opening.initial.work_order_id>",
    "tool_available": true
  },
  "hypothesis": "Calibration succeeds when the work_order_id matches the opening context and the calibrate_bench tool has not been previously invoked. The output 'output:calibrate_bench' is added to available_outputs, consuming 1 work unit and 1 remaining call."
}
```

## W10-010

The action `form_core` successfully produces `output:form_core` when `output:treat_core` is present in the starting stock. This requires one work unit and one remaining call, adding `output:form_core` to available outputs. The prerequisite is confirmed presence of `output:treat_core` (explicit in starting_stock or implicitly via state). Immediate effect: `output:form_core` added, `work_units` and `remaining_calls` each reduced by 1. Hypothesis: `form_core` execution depends on `output:treat_core` availability and succeeds only if present, yielding `processing_completed` with resource costs.

## W10-011

Executing the `package_unit` action successfully adds `output:package_unit` to available outputs, deducting 1 work unit and 1 remaining call. This action succeeds when sufficient resources are available, regardless of prior outputs, as evidenced by consistent processing completion across cases R08, R09, and R10. The hypothesis is that `package_unit` requires only 1 work unit and 1 remaining call, with no explicit input dependencies, and produces `output:package_unit` upon success.

## W10-012

The action `shape_joint` was executed with no missing prerequisites, as the required input `output:activate_joint` was present in all cases. The immediate effect added `output:shape_joint` to available_outputs, consuming 1 work unit and 1 remaining call. Processing succeeded in all instances, confirming that the shaped joint output is generated reliably when the activated joint is available. Hypothesis: When `shape_joint` is called with `output:activate_joint` in the inventory, it produces `output:shape_joint` without failure, consuming 1 work unit and 1 call.

## W10-013

The action `treat_core` consistently produces `output:treat_core` when executed, requiring no prior outputs and consuming 1 work unit and 1 remaining call. Across cases (R01, R13, R14, R18, R20), it successfully adds `output:treat_core` to available_outputs, regardless of initial starting_stock (e.g., presence of `output:activate_joint` or `output:shape_joint` did not affect its execution). Prerequisites include sufficient work_units (≥1) and remaining_calls (≥1), with no inventory conflicts observed. Immediate effects: `output:treat_core` added, `remaining_calls` and `work_units` decremented. Submission tools (`finish_work_order` or `deliver`) are independent of this processing step. Hypothesis: `treat_core` is a standalone operation that does not depend on other outputs, making it a reliable candidate for early execution in work orders requiring `output:treat_core`.

## W10-014

The action `tune_unit` requires no explicit prerequisites beyond the starting_stock, which varies by case but includes outputs like `output:form_core`, `output:assemble_unit`, and `output:treat_core`. It produces `output:tune_unit`, consumes 1 work unit and 1 remaining call. Immediate effect: `output:tune_unit` added to available_outputs, `remaining_calls` and `work_units` reduced by 1. Submissions (e.g., `finish_work_order` or `deliver`) are separate and depend on deliverable-specific rules, not this action's output directly.

## W10-015

The action `deliver` was successfully executed in all cases (R08, R09, R10) with the **immediate effect** of `publication_accepted` and termination of the work order. **Prerequisites** included pre-existing outputs (e.g., `output:treat_core`, `output:activate_joint`, `output:shape_joint`) in `available_outputs` and correct use of the `deliver` submission tool. **Resource changes** were minimal: `work_units` remained unchanged, and `remaining_calls` decreased by 1. The **hypothesis** is that successful delivery depends on (1) all required outputs being present in `available_outputs` (as per `starting_stock`), and (2) correct submission tool alignment with the `required_output` (`delivered`). No evidence of missing inputs or resource depletion; all cases met acceptance rules without prior processing failures.

## W10-016

The submission via finish_work_order succeeds only when the required_output (product-luma or product-vela) is explicitly present in available_outputs, not merely its component parts. Counterexamples show that missing assemble_unit or the product itself caused rejection, confirming that the required_output must be directly available. The hypothesis conflated component availability with product presence, but inventory checks reveal that only the final product’s presence satisfies acceptance rules. Prerequisites like form_core, treat_core, and assemble_unit are intermediate steps, not standalone acceptance criteria. Work units and remaining calls are secondary to the direct availability of the required_output. Uncertainty remains about indirect dependencies, but the revised rule aligns with observed outcomes.

## W10-017

The action 'deliver' was attempted with work_order_id 'w01-suite-W10-training-R20', but resulted in 'publication_rejected' due to incomplete required outputs. Pre-delivery available_outputs included 'output:activate_joint', 'output:shape_joint', and others, but critical prerequisites like 'output:assemble_unit' or 'output:package_unit' were absent. The feedback indicates 5 of 6 required outputs were completed, suggesting a missing step (e.g., assembly or tuning) prevented delivery acceptance. The hypothesis: the missing required output (e.g., 'output:assemble_unit') caused the 'publication_rejected' status, as product delivery requires all acceptance rule outputs to be present.

## W10-018

The action 'finish_work_order' was called with the required output 'product-luma' (case R18) and 'product-vela' (case R19), but both submissions resulted in 'publication_rejected'. The immediate effect reflects that the required product output was absent from the available_outputs before submission. In R18, available_outputs included 'output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core' but not 'product-luma'. In R19, available_outputs included additional items like 'output:assemble_unit' but still lacked 'product-vela'. The hypothesis is that the absence of the required product output in available_outputs caused the rejection, as the submission tool 'finish_work_order' requires the target product to be fully produced and present in available_outputs for acceptance. The operation status 'publication_rejected' indicates the deliverable did not meet acceptance rules, likely due to incomplete processing steps required to generate the target product.
