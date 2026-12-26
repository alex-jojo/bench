# L1 Skill Library

## W04-001

Identified missing prerequisite for activate_joint: the shaped joint output was not available in starting_stock, leading to candidate_void status. The action attempted to produce output:activate_joint but failed due to missing input, as evidenced by the terminal_cause 'missing_processing_prerequisite' and the absence of output:shape_joint in available_outputs. Resource costs included 1 work unit and 1 remaining call. Submission via finish_work_order was not triggered as the required output was not completed.

## W04-002

The action **assemble_unit** was attempted with work_order_id **w01-suite-W04-training-R14**, but failed with **operation_status: candidate_void** due to a **missing_processing_prerequisite**. Pre-call inventory included available outputs: `output:activate_joint`, `output:calibrate_bench`, `output:form_core`, `output:treat_core`, `output:tune_unit`, but none were confirmed as prerequisites for `assemble_unit`. The operation consumed 1 work unit and 1 remaining call, marking `candidate_voided: true` and ending the work order. No outputs were added; all prior available outputs were retained. The failure stemmed from incomplete processing prerequisites, as indicated by `terminal_cause: missing_processing_prerequisite` in feedback. Submission via `finish_work_order` was not triggered, and the workpiece was scrapped.

## W04-003

The action `form_core` was executed with work_order_id `w01-suite-W04-training-R11`, but failed with status `candidate_void` due to a missing processing prerequisite. Pre-call inventory included `output:calibrate_bench` and `output:tune_unit`, yet the required input for `form_core` was unmet, leading to workpiece scrapping. Work_units decreased by 1, remaining_calls by 1, and available_outputs were removed. The hypothesis is that `form_core` required an unprovided input (not in available_outputs) despite the calibrated fixture being present, causing irreversible failure. No direct evidence confirms the specific missing input, but the prerequisite absence is certain.

## W04-004

Identified that the `package_unit` action failed due to missing prerequisites (`assemble_unit` and `tune_unit`), as evidenced by the `missing_processing_prerequisite` terminal cause and the absence of these outputs in both cases. The operation required these outputs to proceed, but they were not present in the available_outputs before the call. This aligns with the feedback showing incomplete required outputs (3/5 completed) and the inability to produce `output:package_unit` without them. The hypothesis is that `package_unit` depends on `assemble_unit` and `tune_unit`, which were not completed in either case, leading to the `candidate_void` status.

## W04-005

```json
{
  "skill": "The action **shape_joint** was attempted with work_order_id w01-suite-W04-training-R13 but failed due to **missing_processing_prerequisite**. The required output *output:shape_joint* could not be produced because no prior processing steps (e.g., core formation or treatment) were completed, as indicated by the starting_stock stating no listed processing had been performed. The immediate effect was **candidate_void** status, ending the work order, consuming 1 work unit, and reducing remaining calls by 1. Available outputs before the call included *output:calibrate_bench*, *output:form_core*, *output:treat_core*, and *output:tune_unit*, none of which are prerequisites for *shape_joint*. The failure aligns with the terminal cause *missing_processing_prerequisite*, confirming that the operation required unmet dependencies.
}
```

## W04-006

The action `tune_unit` was executed with work_order_id `w01-suite-W04-training-R15`, targeting `output:tune_unit`. The operation failed with `candidate_void` status due to a missing processing prerequisite, despite the presence of `output:treat_core` in starting_stock. This consumed 1 work unit and 1 remaining call, ending the work order. Available outputs before the call included `output:activate_joint`, `output:assemble_unit`, `output:form_core`, `output:shape_joint`, and `output:treat_core`, but the tuning station required additional unmet dependencies (e.g., untreated core or missing assembly steps). The failure was irreversible, and the workpiece was scrapped, confirming the necessity of completing all prerequisites before tuning.

## W04-007

The action `activate_joint` consistently produces `output:activate_joint` when executed, consuming 1 work unit and 1 remaining call. It requires a valid `work_order_id` and sufficient resources (work_units ≥ 1, remaining_calls ≥ 1). Prerequisites vary by case (e.g., starting_stock may include pre-existing outputs like `output:form_core` or `output:treat_core`), but the operation succeeds regardless, adding `output:activate_joint` to available_outputs. Immediate effects include decrementing work_units and remaining_calls, with no failures reported. Hypothesis: `activate_joint` succeeds if the work_order is valid and resources are sufficient, regardless of prior outputs, as long as the operation is not repeated.

## W04-008

The assemble_unit action consistently requires form_core and treat_core outputs, as these are present in all examples. Calibrate_bench appears in some but not all cases, indicating it is not strictly necessary. Work_units decrease by 2-3 per call, suggesting resource limits may indirectly affect success but are not explicitly tied to prerequisites. Tune_unit and other outputs are present in some contexts but not required. Uncertainty remains about whether calibrate_bench's presence influences outcomes or if unobserved factors (e.g., hidden dependencies) affect processing. The hypothesis must acknowledge variable prerequisites and potential resource constraints beyond listed inputs.

## W04-009

The action 'calibrate_bench' was executed with work_order_id as the argument. Prerequisites: No direct inputs required; the work_order_id was valid and resources (work_units, remaining_calls) were sufficient. Immediate effect: Added 'output:calibrate_bench' to available_outputs, decremented remaining_calls by 1 and work_units by 1. Operation status: processing_completed. Hypothesis: Calibrating the bench successfully produces 'output:calibrate_bench' when called with a valid work_order_id and sufficient resources, regardless of other available outputs. Testable condition: The presence of a valid work_order_id and at least 1 work_unit predicts the operation's success, adding 'output:calibrate_bench' and consuming 1 work_unit and 1 call.

## W04-010

The action `form_core` successfully produces `output:form_core` when executed, adding it to `available_outputs` and consuming one work unit and one remaining call. This operation does not require prior outputs like `output:treat_core` (as seen in cases R03, R14, R15 where `treat_core` was absent or not mentioned in starting_stock). The immediate effect is consistent across all cases: `output:form_core` is added, `work_units` and `remaining_calls` decrease by 1. The hypothesis is that `form_core` requires only the workpiece and available resources, not specific prerequisites from `starting_stock`. Submissions (e.g., `finish_work_order` or `deliver`) later depend on the completed `form_core` output, but the processing itself is independent of prior steps.

## W04-011

The action `package_unit` was executed successfully in all cases, adding `output:package_unit` to available_outputs while decrementing remaining_calls and work_units by 1 each. Prerequisites included existing `output:treat_core`, `output:form_core`, and optionally `output:calibrate_bench` or `output:tune_unit` in starting_stock. Resource costs were consistent (1 work unit, 1 call). Immediate effects confirmed processing completion without failure. The hypothesis: `package_unit` succeeds when required inputs (treat_core, form_core) are present, and resource limits are not exceeded, enabling progression toward delivery submission.

## W04-012

The action `shape_joint` produces `output:shape_joint` only when `output:activate_joint` is present in available_outputs, as evidenced by a counterexample where the operation failed (`candidate_void`) due to its absence. All successful cases included `output:activate_joint`, confirming it as a necessary prerequisite. Other starting_stock items like `form_core` or `treat_core` do not directly affect `shape_joint` execution. The revised rule requires explicit verification of `output:activate_joint` before invoking `shape_joint` to avoid failure. No other dependencies or exceptions are supported by the evidence.

## W04-013

The action `treat_core` requires no explicit prerequisites beyond the initial workpiece and available resources. It produces `output:treat_core` by consuming one work unit and one remaining call. Immediate effects include adding `output:treat_core` to available outputs, decrementing `work_units` and `remaining_calls` by 1. Success depends on sufficient resources (work_units > 0, remaining_calls > 0) and no prior conflicts. Hypothesis: `treat_core` succeeds when called with unspent resources and no prior treatment, yielding `output:treat_core` as a direct product.

## W04-014

The action 'tune_unit' successfully produces 'output:tune_unit' while decrementing work_units and remaining_calls by 1, as observed in 11 consistent cases. However, a counterexample shows a 4-unit decrement, suggesting potential anomalies or unaccounted factors. The required prerequisites (1 work unit, 1 remaining call) are sufficient for execution, but the discrepancy in the counterexample introduces uncertainty about resource consumption consistency. No submission tools are triggered, and the operation status remains 'processing_completed' without resource exhaustion or missing prerequisites.

## W04-015

The deliver action succeeds when the required outputs (form_core, treat_core, calibrate_bench) are present in available_outputs, not merely starting_stock. The counterexample shows that even if these outputs are listed in starting_stock, their absence from available_outputs leads to failure. Thus, the prerequisite is their current availability, not prior presence in stock. Uncertainty remains about whether starting_stock is checked alongside available_outputs, but the evidence confirms availability as the decisive factor. Other conditions, like work_units or remaining_calls, are not directly tied to deliver’s success in these cases.

## W04-016

The action `finish_work_order` was executed with the argument `work_order_id` set to the respective target work order IDs (`w01-suite-W04-training-R04` and `w01-suite-W04-training-R05`). The immediate effect was `publication_accepted`, confirming the deliverable met acceptance criteria. **Prerequisites**: In both cases, the required outputs (`product-solis` and `product-luma`) were implicitly satisfied by prior processing (e.g., `output:form_core`, `output:treat_core` in R04; full processing chain in R05). **Inventory before submission**: R04 had `output:form_core`, `output:treat_core`, and `output:activate_joint` available; R05 included additional outputs like `output:assemble_unit`. **Resource cost**: 2 work units spent in R04, 5 in R05. **Hypothesis**: The successful submission relied on the presence of all required outputs (as per `starting_stock` and prior processing) and correct use of `finish_work_order` as the submission tool, aligning with the target deliverable.

## W04-017

The required_output 'delivered' does not depend on an unlisted final product output, as counterexamples show deliver succeeded without it. However, the rejected case indicates absence of necessary outputs (like assemble_unit or package_unit) caused failure, suggesting delivery requires specific completed steps. Uncertainty remains whether these steps are explicitly named in available_outputs or implicitly composed from existing ones. Testable conditions require verifying if deliver succeeds only when critical processing steps (e.g., assemble_unit, package_unit) are present in available_outputs, as their absence correlates with rejection.

## W04-018

```json
{
  "action": "finish_work_order",
  "prerequisites": {
    "available_outputs": [
      "output:calibrate_bench",
      "output:form_core",
      "output:treat_core",
      "output:tune_unit"
    ],
    "missing_required_output": "product-solis/product-luma"
  },
  "immediate_effect": {
    "operation_status": "publication_rejected",
    "inventory_changes": {
      "removed": ["output:activate_joint", "output:shape_joint"],
      "unchanged": ["output:calibrate_bench", "output:form_core", "output:treat_core", "output:tune_unit"]
    }
  },
  "hypothesis": "Submission failed due to incomplete required outputs (product-solis/product-luma) despite present calibrated fixture and partial processing. The workpiece lacked final assembly/packaging outputs needed for product qualification." 
}
```
