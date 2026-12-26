# L1 Skill Library

## W12-001

```json
{
  "skill": "The action \"assemble_unit\" was attempted with work_order_id \"w01-suite-W12-training-R13\" but resulted in \"candidate_void\" due to a missing processing prerequisite. The pre-call inventory included available outputs [output:activate_joint, output:calibrate_bench, output:shape_joint, output:treat_core, output:tune_unit], but the assembly station likely required an unmet dependency (e.g., a missing intermediate output or resource). The operation consumed 1 work unit and 1 remaining call, ending the work order with a scrapped status. The hypothesis is that the assembly station required an unproduced output (e.g., output:form_core or output:treat_core) not present in the available_outputs, triggering the irreversible failure.",
  "immediate_effect": {
    "operation_status": "candidate_void",
    "outputs_changed": {
      "added": [],
      "removed": ["output:assemble_unit"],
      "replaced": []
    },
    "resource_costs": {
      "work_units": -1,
      "remaining_calls": -1
    }
  },
  "hypothesis": "The \"assemble_unit\" failure stemmed from a missing prerequisite not explicitly listed in available_outputs, such as an unproduced core-forming or tuning output, which was required but absent.",
  "evidence": {
    "pre_call_inventory": {
      "available_outputs": ["output:activate_joint", "output:calibrate_bench", "output:shape_joint", "output:treat_core", "output:tune_unit"],
      "work_units": 20,
      "remaining_calls": 28
    },
    "terminal_cause": "missing_processing_prerequisite",
    "feedback": {
      "scrapped": true,
      "work_units_spent": 5,
      "new_required_outputs_completed": 1,
      "new_required_outputs_total": 3
    }
  }
}
```

## W12-002

The action `calibrate_bench` was attempted with work_order_id `w01-suite-W12-training-R14`, but failed due to a missing processing prerequisite. Pre-call inventory confirmed `output:treat_core` was present (from starting_stock), but the required input for `calibrate_bench` (not explicitly named in available_outputs) was absent. This triggered a `candidate_void` status, ending the work_order and scrapping the workpiece. Immediate effects: `candidate_voided` and `work_order_ended` became true, `work_units` decreased by 1, and `remaining_calls` dropped by 1. The failure aligns with feedback citing `missing_processing_prerequisite` as the terminal cause, despite `treat_core` being present. Hypothesis: The `calibrate_bench` operation requires an unlisted prerequisite not satisfied by the available_outputs, leading to irreversible failure.

## W12-003

The action `form_core` was attempted with work_order_id `w01-suite-W12-training-R11`, but failed with status `candidate_void` due to a missing prerequisite. Pre-call inventory included `output:activate_joint`, `output:calibrate_bench`, `output:shape_joint`, and `output:tune_unit`, but `output:form_core` was not produced. Resource costs: 1 work unit and 1 remaining call consumed. The failure likely stems from unmet dependencies (e.g., missing `output:treat_core` or `output:assemble_unit`), as these are implicit prerequisites for core formation. The hypothesis: `form_core` requires prior completion of `treat_core` and `assemble_unit`, which were not confirmed in the available_outputs, leading to the `candidate_void` status.

## W12-004

The `package_unit` action requires `assemble_unit` and `calibrate_bench` as prerequisites, as their absence correlates with failure (e.g., R16, R17). However, a counterexample shows success when both are present, indicating they are necessary but not universally sufficient. The second example (expected `candidate_void` despite both prerequisites) suggests unlisted dependencies or contextual factors may override this pattern. Without further data, uncertainty remains about additional required inputs or conditions that could influence outcomes. Cases with missing prerequisites align with failure, but the counterexample highlights potential exceptions or unobserved variables affecting the result.

## W12-005

The action `shape_joint` was attempted with work_order_id `w01-suite-W12-training-R12`, but failed with `operation_status: candidate_void` due to `missing_processing_prerequisite`. Pre-call inventory included `output:form_core`, `output:treat_core`, and `output:assemble_unit` (though the latter may be extraneous). The action consumed 1 work unit and 1 remaining call, ending the work order and marking it as `candidate_voided`. The failure likely stemmed from an unmet prerequisite not explicitly listed in available_outputs, despite the presence of `output:form_core` and `output:treat_core` (as per starting_stock and inspection logs). Hypothesis: The `shape_joint` tool requires an unlisted input or a prior operation (e.g., `calibrate_bench`) not completed, though evidence does not confirm this.

## W12-006

The action `tune_unit` failed with status `candidate_void` due to a missing prerequisite. Pre-call inventory included available outputs: `output:activate_joint`, `output:assemble_unit`, `output:form_core`, `output:shape_joint`, `output:treat_core`, but none satisfied the `tune_unit` requirement. The operation consumed 1 work unit and 1 call, leaving `work_units=18` and `remaining_calls=26`. The work order ended with `candidate_voided=true`, rejecting the deliverable `output:tune_unit` via `finish_work_order`. Hypothesis: `tune_unit` requires unmet prerequisites (e.g., missing intermediate outputs or unfulfilled dependencies) to succeed, as no prior processing steps (e.g., core-forming, joint-shaping) were completed to generate necessary inputs.

## W12-007

The action `activate_joint` with argument `work_order_id` produces `output:activate_joint`, consumes 1 work unit and 1 remaining call. Prerequisites: no prior activation of the joint. Immediate effect: adds `output:activate_joint` to available outputs. Hypothesis: `activate_joint` succeeds when called with a valid work_order_id and no prior activation, consuming 1 work unit and 1 call, adding `output:activate_joint` to available outputs.

## W12-008

The action `assemble_unit` was executed across multiple work orders, successfully producing `output:assemble_unit` in all cases. Prerequisites varied by starting_stock (e.g., presence of `output:treat_core`, `output:activate_joint`, etc.), but no explicit input requirements were enforced for `assemble_unit` itself. Immediate effects included adding `output:assemble_unit` to available_outputs, decrementing `remaining_calls` and `work_units` by 1. No failures occurred; all operations completed. Hypothesis: `assemble_unit` requires only the workpiece and available resources, with no mandatory pre-existing outputs beyond those specified in starting_stock.

## W12-009

The action `calibrate_bench` with argument `work_order_id` consistently produces `output:calibrate_bench` and consumes 1 work unit and 1 remaining call across all cases. **Prerequisites**: No explicit inputs required (tool has no prerequisites). **Immediate effect**: Adds `output:calibrate_bench` to `available_outputs`, reduces `work_units` by 1, and decrements `remaining_calls` by 1. **Hypothesis**: When `calibrate_bench` is executed with a valid `work_order_id`, it successfully generates `output:calibrate_bench` and deducts resources, regardless of the work order's specific target (e.g., product delivery, fixture calibration). This aligns with the tool's description and observed outcomes (`operation_status: processing_completed` in all cases). Resource costs are consistent (1 work unit, 1 call), and no failures or missing inputs were recorded.

## W12-010

The action `form_core` requires the prerequisite `output:treat_core` in starting_stock. It produces `output:form_core`, consumes 1 work unit, and reduces remaining_calls by 1. Immediate effect: adds `output:form_core` to available_outputs. Resource costs: 1 work unit, 1 call. Hypothesis: `form_core` succeeds if `output:treat_core` is present, yielding `output:form_core` and decrementing work_units/remaining_calls. Failed cases (R12, R14, R15) show lower rewards but still process `form_core` with `output:treat_core` present, suggesting `output:treat_core` is not a strict input but may influence acceptance rules downstream.

## W12-011

The `package_unit` action successfully produced `output:package_unit` when executed, adding it to `available_outputs` and consuming 1 work unit and 1 remaining call. This occurred in cases where `output:activate_joint`, `output:treat_core`, and other prerequisites were already present in `available_outputs` per `starting_stock`. The immediate effect was confirmed processing completion, with no removals or failures. Resource costs were consistent: `work_units` decreased by 1, and `remaining_calls` by 1. A testable hypothesis is: **If `output:activate_joint` and `output:treat_core` are present in `available_outputs` before calling `package_unit`, then `output:package_unit` will be added, and `processing_completed` will be recorded.** This aligns with the observed outcomes in R08–R10, where these inputs were confirmed in `starting_stock`.

## W12-012

The action `shape_joint` produces `output:shape_joint` only when `output:activate_joint` is present in available outputs. This is supported by consistent success in 12 cases where `output:activate_joint` was confirmed before execution, and a single counterexample where absence of `output:activate_joint` caused `candidate_void`. The prerequisite is strictly necessary: no instances show `shape_joint` succeeding without it. Work units and calls are consumed regardless of success, but output availability determines execution validity. Uncertainty remains about indirect dependencies or alternative pathways not tested.

## W12-013

The action 'treat_core' produces 'output:treat_core' when executed on a workpiece lacking this output. Prerequisites include the workpiece's presence (via starting_stock) and absence of prior 'treat_core' execution. Immediate effects add 'output:treat_core' to available_outputs, decrementing work_units and remaining_calls by 1. Resource costs are consistent across cases (work_units -1, remaining_calls -1). Hypothesis: 'treat_core' succeeds if the workpiece exists and 'output:treat_core' is not already present, yielding processing_completed with the output added. Submission status depends on downstream acceptance rules, not directly on this step.

## W12-014

The action `tune_unit` is executed when the required output (e.g., `product-orion`, `delivered`, or specific processing outputs) is not already present in the starting_stock. Prerequisites include the availability of `output:activate_joint` (common in 7/10 cases) and sufficient work_units (initially 24, decremented by 1 per call). The immediate effect adds `output:tune_unit` to available_outputs, reduces work_units by 1, and decrements remaining_calls by 1. No input dependencies are explicitly required beyond starting_stock. The operation succeeds in all cases (processing_completed), but later deliverable acceptance depends on additional unobserved steps (e.g., assembly, packaging, or calibration). Hypothesis: `tune_unit` requires only `output:activate_joint` and work_units; its success does not guarantee deliverable acceptance without subsequent operations.

## W12-015

The `deliver` action was executed with the `work_order_id` argument, resulting in `publication_accepted` status. This action succeeded when the required outputs (e.g., `output:activate_joint`, `output:treat_core`) were present in `available_outputs`, which were then removed post-delivery. Resource costs remained unchanged (work_units: 17–19, remaining_calls: 24–27), and `work_order_ended` was set to true. The hypothesis is that the deliver action succeeded due to the presence of necessary outputs, fulfilling the delivery acceptance rule without requiring all possible processing steps.

## W12-016

The action `finish_work_order` was executed with the required output `product-orion` and submission tool `finish_work_order`, resulting in `publication_accepted`. Pre-call inventory included all listed outputs (`output:activate_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:form_core`, `output:shape_joint`, `output:treat_core`, `output:tune_unit`) for both cases, though starting_stock varied (e.g., R05 had `output:treat_core`, R07 had `output:shape_joint`, `output:activate_joint`, `output:calibrate_bench`). The work_order_ended status transitioned to `true`, and remaining_calls decreased by 1. Resource costs (work_units) remained unchanged. Immediate effect: no outputs added/removed; operation status confirmed as `publication_accepted`. Hypothesis: The presence of all required outputs and correct submission tool usage fulfilled the deliverable, ensuring acceptance without inventory depletion or prerequisite failure.

## W12-017

The action 'deliver' was attempted with work_order_id 'w01-suite-W12-training-R20', resulting in 'publication_rejected' due to incomplete required outputs. Pre-call available_outputs included 'output:activate_joint', 'output:shape_joint', and others, but critical processing like 'assemble_unit' or 'form_core' may have been missing or unverified. The submission failed despite 5/6 required outputs being completed, indicating a gap in meeting the product's full acceptance criteria. Hypothesis: The rejection stemmed from unfulfilled dependencies (e.g., missing 'assemble_unit') or incomplete validation of the delivered product, as the required_output 'delivered' demands all acceptance rules be satisfied.

## W12-018

The action `finish_work_order` with target `product-orion` failed due to missing required outputs. In both cases, the submission lacked critical intermediate outputs (e.g., `assemble_unit`, `package_unit`) necessary for product acceptance. The available outputs included pre-existing items like `form_core` or `treat_core` but not the final assembly or packaging steps required to produce `product-orion`. The hypothesis is that incomplete processing of assembly and packaging operations caused the `publication_rejected` status, as these steps are likely prerequisites for the target product.
