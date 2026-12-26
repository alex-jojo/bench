# L1 Skill Library

## W08-001

The failure of `assemble_unit` with `candidate_void` in R13 and R14 stemmed from missing prerequisites, specifically the absence of `output:form_core` (R13) or incomplete processing (R14). However, counterexamples show `assemble_unit` succeeded when `output:form_core` was present, contradicting claims about unlisted dependencies like `output:tune_unit` or `output:package_unit`. The required prerequisite appears to be `output:form_core`, as its absence directly caused failure in R13, while its presence enabled success in counterexamples. Uncertainty remains about additional dependencies not explicitly tested, as some cases lacked clear prerequisites but still succeeded. The rule is: `assemble_unit` requires `output:form_core` and any other unlisted inputs must be inferred from consistent examples, but these are not definitively identified here.

## W08-002

The action `calibrate_bench` failed with status `candidate_void` due to a missing prerequisite. Pre-call inventory included available outputs: `output:activate_joint`, `output:form_core`, `output:shape_joint`, `output:treat_core`, but none of these satisfied the calibration's requirements. The operation consumed 1 work unit and 1 remaining call, leaving `work_units:19` and `remaining_calls:27`. The failure was recorded as `missing_processing_prerequisite`, indicating the tool required unmet conditions (e.g., unprocessed stock or missing dependencies). No outputs were added; the work order ended with `candidate_voided: true`. Hypothesis: Calibration requires unprocessed stock or a prior step not executed, but starting_stock explicitly stated no prior processing, ruling out indirect dependencies.

## W08-003

The action `form_core` failed with status `candidate_void` due to a missing processing prerequisite, despite available outputs `output:activate_joint` and `output:shape_joint`. Pre-call inventory included `output:activate_joint` (from starting_stock) and `output:shape_joint` (completed via `shape_joint`), but the required input for `form_core` was unmet. This triggered workpiece scrapping, reduced `work_units` by 1, and ended the work order. The failure aligns with the `missing_processing_prerequisite` terminal cause, confirming that `form_core` depends on an unlisted or unfulfilled input not present in the available_outputs.

## W08-004

The failure of `package_unit` with status **candidate_void** due to **missing_processing_prerequisite** is supported by the absence of `output:assemble_unit` and `output:tune_unit` in the original case, which were present in counterexamples where `package_unit` succeeded. This confirms these outputs are prerequisites. However, the original case’s missing prerequisites (not present in starting_stock) directly caused the failure, while counterexamples show their presence enables success. No other prerequisites are confirmed, and uncertainty remains about additional dependencies not tested. The required condition is the availability of `assemble_unit` and `tune_unit` before invoking `package_unit`.

## W08-005

The action **shape_joint** was attempted with work_order_id **w01-suite-W08-training-R12**, but failed with **candidate_void** due to a missing prerequisite. Pre-call inventory included **output:form_core** and **output:treat_core**, yet the operation required unmet inputs. The workpiece was scrapped, and **work_units** (24 → 22) and **remaining_calls** (32 → 28) were consumed. The failure stems from incomplete processing dependencies, as **output:form_core** alone does not satisfy the **shape_joint** tool’s requirements. Hypothesis: The **shape_joint** operation requires an unfulfilled input (e.g., a pre-treated joint or calibration step) not present in the available_outputs, despite **output:form_core** being completed.

## W08-006

```json
{
  "skill": "The action 'treat_core' was attempted but resulted in 'candidate_void' due to an irreversibly failed operation. The pre-call inventory included 'output:form_core' and 'output:treat_core' (from starting_stock), but the system detected that 'output:treat_core' was already present, rendering the operation redundant. This triggered a 'reprocessing_initially_spent_operation' failure, consuming 1 work unit and 1 remaining call. The workpiece was scrapped, and 'work_order_ended' was set to true. The immediate effect removed 'output:treat_core' from available_outputs (via candidate_void) and reduced work_units to 22. The hypothesis is that the presence of 'output:treat_core' in starting_stock precluded the operation's necessity, causing the failure." 
}
```

## W08-007

The tuning station's `tune_unit` action succeeded in counterexamples despite `assemble_unit` and `shape_joint` being present, contradicting the hypothesis that missing prerequisites caused the original failure. Available outputs in both scenarios included these items, yet the original case failed with `candidate_void`, suggesting unobserved factors like resource limits or work order constraints. Since no definitive prerequisites are confirmed, the required conditions remain uncertain. The hypothesis about intermediate steps is invalid, as success occurred without them. Further analysis of unobserved variables is needed.

## W08-008

The action 'activate_joint' successfully produces 'output:activate_joint' when executed with sufficient work_units (≥1) and remaining_calls (≥1), regardless of prior processing or available outputs. All observed cases (R03, R15, R16, R17) show success under these conditions, with no direct prerequisites beyond initial stock and resource availability. The third example (prediction: null vs. expected: processing_completed) introduces uncertainty about whether partial prior outputs (e.g., 'output:treat_core' alone) might be sufficient or if the discrepancy reflects an unobserved case. Resource limits and unspent calls are critical, while other outputs appear optional. No failures were observed, supporting the hypothesis that 'activate_joint' depends solely on unspent work_units and calls.

## W08-009

The action 'assemble_unit' requires all four pre-existing outputs ('output:activate_joint', 'output:form_core', 'output:shape_joint', 'output:treat_core') in starting_stock to produce 'output:assemble_unit'. This adds the new output to available_outputs while decrementing remaining_calls and work_units by 1. The operation succeeds only when all prerequisites are met, as evidenced by consistent processing_completion status across cases. Counterexamples confirm that missing any of these four outputs results in 'candidate_void' status, validating their necessity. The hypothesis remains: 'The presence of all four specified starting_stock outputs predicts successful 'assemble_unit' execution, adding 'output:assemble_unit' with resource costs.'

## W08-010

The `calibrate_bench` action was executed across multiple cases (R06-R19), requiring pre-existing outputs like `output:activate_joint`, `output:form_core`, and `output:treat_core` (as per `starting_stock`). It successfully produced `output:calibrate_bench`, added to `available_outputs`, while decrementing `work_units` (by 1) and `remaining_calls` (by 1). All cases reported `operation_status: processing_completed` with no irreversible failures. The action's prerequisites were met via initial stock, and its immediate effect included resource deductions and output addition. Submission tools (`finish_work_order`/`deliver`) were not invoked here, as this step precedes product delivery or acceptance. Hypothesis: `calibrate_bench` requires prior core/joint outputs and yields `output:calibrate_bench` on success, with no dependency on later steps.

## W08-011

The **form_core** action produces **output:form_core** by consuming 1 work unit and 1 remaining call. It requires no direct inputs beyond what is already in **starting_stock**, which in most cases included **output:treat_core** (present in 7/10 cases). The immediate effect adds **output:form_core** to available_outputs, with no outputs removed. Resource costs are consistent: -1 work unit and -1 remaining call per execution. A hypothesis: **form_core** succeeds when **output:treat_core** is present in starting_stock (observed in 7/10 cases where it was explicitly listed), though this is not a strict rule as 3/10 cases lacked it but still executed. The action does not depend on other outputs like **output:activate_joint** or **output:shape_joint**. Submission tools vary, but **form_core** itself is a processing step, not a deliverable.

## W08-012

The action `package_unit` was executed successfully in all cases, adding `output:package_unit` to available_outputs while decrementing `remaining_calls` and `work_units` by 1. Prerequisites included pre-existing outputs like `output:activate_joint`, `output:treat_core`, and `output:shape_joint` (as per starting_stock). No explicit input requirements for `package_unit` were enforced, but its execution relied on prior processing steps. The immediate effect was consistent across cases: processing_completed with `output:package_unit` added. Resource costs were minimal (1 call, 1 work unit). Hypothesis: `package_unit` succeeds when required outputs (e.g., treated core, shaped joint) are present in available_outputs, as these were confirmed in starting_stock for all cases.

## W08-013

The action `shape_joint` produces `output:shape_joint` when executed, consuming 1 work unit and 1 remaining call. Prerequisites include an intact workpiece and no prior execution of this operation in the current work order. Immediate effects include adding `output:shape_joint` to available outputs, decrementing `work_units` by 1, and reducing `remaining_calls` by 1. This holds across cases where starting_stock varies (e.g., presence of `output:activate_joint` or others is irrelevant to this operation's success).

## W08-014

The `treat_core` action requires sufficient resources (work_units ≥ 1, remaining_calls ≥ 1) and absence of prior `output:treat_core` in available_outputs, not starting_stock. The counterexample confirms that pre-existing `output:treat_core` in available_outputs (from `form_core`) blocks execution, aligning with the revised rule. Other outputs like `output:activate_joint` or `output:shape_joint` do not interfere. Immediate effects add `output:treat_core` to available_outputs while consuming 1 work unit and 1 call. Submission tools remain unrelated to this condition. The rule clarifies dependency on available_outputs, not starting_stock contents, resolving the initial contradiction.

## W08-015

```json
{
  "action": "tune_unit",
  "arguments": {"work_order_id": "w01-suite-W08-training-<case>"},
  "immediate_effect": {
    "operation_status": "processing_completed",
    "added": ["output:tune_unit"],
    "removed": [],
    "resource_costs": {
      "remaining_calls": -1,
      "work_units": -1
    }
  },
  "prerequisites": {
    "available_outputs": [
      "output:activate_joint",
      "output:treat_core",
      "output:form_core",
      "output:shape_joint"
    ],
    "starting_stock": "Includes activated joint, treated core, and shaped joint outputs (case-dependent)"
  },
  "hypothesis": "tune_unit succeeds when required starting_stock (activated joint, treated core, shaped joint) is present, and remaining_calls/work_units > 0. Output:output:tune_unit is added, consuming 1 work unit and 1 call."
}
```

## W08-016

The deliver action was executed with the required outputs present in the available_outputs, leading to publication acceptance. Prerequisites included the presence of treated core, activated joint, and shaped joint (varied by case), which were confirmed in starting_stock. The immediate effect was work_order_ended set to true, remaining_calls decreased by 1, and no work_units consumed. Resource costs were minimal, with only call counts affected. The hypothesis is that the deliver action succeeds when all required outputs are present in available_outputs, as evidenced by the consistent publication_accepted status across cases with varying starting_stock configurations.

## W08-017

The action `finish_work_order` was executed with the argument `work_order_id: w01-suite-W08-training-R07`. The immediate effect was `publication_accepted`, ending the work order and reducing `remaining_calls` by 1. Pre-call inventory included required outputs `output:activate_joint`, `output:form_core`, and `output:treat_core` (per starting_stock), alongside others. No outputs were explicitly added or removed by this action; the submission succeeded because the required_output `product-nova` was met via existing stock. Resource cost: 1 call. Hypothesis: The required_output was fulfilled by pre-existing outputs, satisfying acceptance rules without additional processing. Uncertainty: Whether other outputs (e.g., `assemble_unit`, `tune_unit`) were indirectly required but not explicitly ruled out by the evidence.

## W08-018

The delivery failure stemmed from missing required outputs in the acceptance rule. While the initial hypothesis cited package_unit and treat_core as missing, counterexamples show these outputs alone are insufficient. The acceptance rule likely requires additional, unspecified outputs (e.g., assemble_unit, tune_unit) not confirmed in the initial case. The counterexamples, which included package_unit and treat_core alongside other completed steps, achieved acceptance, indicating these outputs are necessary but not sufficient. The uncertainty lies in identifying all required outputs beyond package_unit and treat_core, as their absence in the initial case caused rejection despite partial completion of other steps.

## W08-019

The submission failed because the required_output 'product-nova' was absent from available_outputs, despite completing 5 of 6 processing steps (form_core, treat_core, etc.). The product acceptance rule likely requires 'product-nova' to be explicitly present, not just derived from intermediate outputs. The counterexample shows that when 'product-nova' is available, submission succeeds, confirming its necessity. However, uncertainty remains about whether 'product-nova' is a direct output of a missing processing step or a derived product, as no tool explicitly produces it. The rule appears to mandate its presence in available_outputs for acceptance, making its absence the sole cause of rejection.
