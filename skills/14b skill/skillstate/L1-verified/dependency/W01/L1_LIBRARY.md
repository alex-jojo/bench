# L1 Skill Library

## W01-001

The `assemble_unit` tool's failure in R13 and R14 (candidate_void) correlates with missing prerequisites not explicitly stated in its description. Both cases lacked `output:form_core` or `output:shape_joint`, which may be required but remain unconfirmed due to the tool's lack of specified dependencies. The hypothesis that `assemble_unit` depends on prior processing (e.g., `form_core` or `shape_joint`) aligns with the observed failures but cannot be definitively validated, as the tool's description does not list prerequisites. The `candidate_void` status and work order termination in both cases suggest unmet conditions, though the exact prerequisites remain uncertain. Submission via `finish_work_order` failed because `output:assemble_unit` was never produced, reinforcing the dependency on unconfirmed prior steps. The absence of explicit requirements in the tool's description leaves the necessary conditions for `assemble_unit` unresolved, making the failure's cause partially inferred rather than directly verifiable.

## W01-002

{"action": "form_core", "arguments": {"work_order_id": "w01-suite-W01-training-R11"}, "immediate_effect": {"operation_status": "candidate_void"}, "prerequisites": {"required_output": "output:form_core", "inputs": ["output:activate_joint"]}, "result": {"outputs_removed": ["output:shape_joint"], "outputs_added": [], "status": "candidate_void"}, "hypothesis": "The form_core action failed due to a missing_processing_prerequisite, possibly an untracked input dependency or incomplete preparation despite the presence of output:activate_joint in available_outputs."}

## W01-003

Identified missing prerequisite for packaging operation: The 'package_unit' action failed with 'candidate_void' because required intermediate outputs (e.g., 'assemble_unit' or 'tune_unit') were not present in the available_outputs before execution, despite 'treat_core' and 'form_core' being available. The operation consumed 1 work unit and 1 remaining call, but no new outputs were added due to incomplete dependencies.

## W01-004

The action `shape_joint` failed with status `candidate_void` due to a missing prerequisite, as indicated by the terminal cause `missing_processing_prerequisite`. Before the call, available outputs included `output:calibrate_bench`, `output:form_core`, and `output:treat_core`. However, the operation's failure resulted in `output:form_core` being removed from available outputs, and the workpiece was scrapped. The required output `output:shape_joint` was never produced. The work order ended with `work_order_ended: true`, `candidate_voided: true`, and `work_units` reduced by 1. The submission tool `finish_work_order` was not used, as the deliverable was not completed. The hypothesis is that the missing prerequisite likely involved an unmet dependency, such as an incomplete or absent input required for `shape_joint`, despite `output:form_core` being listed as available before the action.

## W01-005

```json
{
  "action": "tune_unit",
  "arguments": {"work_order_id": "w01-suite-W01-training-R15"},
  "prerequisites": {
    "available_outputs_before": [
      "output:activate_joint",
      "output:calibrate_bench",
      "output:form_core",
      "output:shape_joint",
      "output:treat_core"
    ],
    "missing_inputs": [
      "output:assemble_unit",
      "output:package_unit"
    ]
  },
  "immediate_effect": {
    "operation_status": "candidate_void",
    "outputs_changed": {
      "removed": ["output:activate_joint", "output:calibrate_bench", "output:form_core", "output:shape_joint", "output:treat_core"],
      "added": []
    },
    "resource_costs": {
      "work_units": -1,
      "remaining_calls": -1
    }
  },
  "hypothesis": "The 'tune_unit' operation failed due to missing prerequisites (e.g., 'assemble_unit' or 'package_unit' outputs not present in available_outputs). The candidate_void status indicates incomplete processing, likely because required intermediate steps were not executed before tuning." 
}
```

## W01-006

The action 'activate_joint' successfully produces the output 'output:activate_joint' when executed, consuming 1 work unit and 1 remaining call. Prerequisites include the presence of the workpiece (as per starting_stock) and no prior activation of the joint. Immediate effects add 'output:activate_joint' to available_outputs, decrement work_units and remaining_calls by 1. Success depends on initial stock availability and absence of prior activation; failure would require missing inputs or repeated operations, but evidence shows no such cases here. Hypothesis: 'activate_joint' succeeds if the workpiece is present and the operation is uncompleted, adding 'output:activate_joint' and reducing resources as observed.

## W01-007

The action `assemble_unit` successfully produces `output:assemble_unit` when executed, requiring no explicit prerequisites beyond the starting stock's availability. It consumes 1 work unit and 1 remaining call, adding `output:assemble_unit` to `available_outputs`. Across all cases, the operation completes without failure, confirming that the assembly station's input requirements are implicitly satisfied by the initial stock (e.g., treated/core/activated components). The immediate effect is consistent: `output:assemble_unit` is added, `work_units` and `remaining_calls` decrease by 1, and no outputs are removed. The hypothesis is that `assemble_unit` succeeds if the starting stock includes foundational components (treated/core/activated joints) and no prior assembly has been performed, as evidenced by the uniform addition of `output:assemble_unit` and resource deductions across 9 cases with varying initial stocks.

## W01-008

The `calibrate_bench` action produces `output:calibrate_bench` by consuming 1 work unit and 1 remaining call. Prerequisites include no prior execution of this operation and sufficient resources (work_units ≥ 1, remaining_calls ≥ 1). Immediate effect: `output:calibrate_bench` is added to available_outputs, work_units decreases by 1, and remaining_calls decreases by 1. Success is guaranteed when these conditions are met, as observed across 13 cases with varying starting stocks but consistent resource deductions and output generation.

## W01-009

The action 'form_core' requires 'output:treat_core' in available_outputs to succeed, adding 'output:form_core' while consuming 1 work unit and decrementing remaining_calls. This is confirmed by consistent cases where 'output:treat_core' was present, enabling successful processing, and a counterexample where its absence caused 'candidate_void'. The prerequisite is necessary and sufficient when met, as no contradictions exist. Inventory checks before and after processing validate the rule, with 'output:treat_core' as the sole required input. Other outputs like 'output:calibrate_bench' or 'output:activate_joint' do not affect this dependency. The rule aligns with observed outcomes, leaving unobserved cases (e.g., partial inventory states) unresolved.

## W01-010

The `package_unit` action was executed with work_order_id `w01-suite-W01-training-R08`, successfully producing `output:package_unit` and consuming 1 work unit and 1 remaining call. Prerequisites included existing outputs from starting_stock (treated core, formed core, activated joint) and available_outputs (activate_joint, assemble_unit, calibrate_bench, form_core, shape_joint, treat_core, tune_unit). The hypothesis: processing succeeded because required inputs were present, and no missing prerequisites were identified. Immediate effect: `output:package_unit` added to available_outputs; work_units reduced to 19, remaining_calls to 27. Submission via `deliver` remains pending for the `delivered` target.

## W01-011

The action `shape_joint` produces `output:shape_joint` when `output:activate_joint` is present, consuming 1 work unit and 1 remaining call. This adds `output:shape_joint` to available outputs, enabling subsequent steps like product assembly (e.g., `product-nova`, `product-luma`) or delivery. Prerequisites include `output:activate_joint` in starting_stock, confirmed in 14/14 cases. Immediate effect: `output:shape_joint` added, `work_units` and `remaining_calls` reduced by 1. No failures observed; success depends on prior availability of `output:activate_joint` and unspent resources. Hypothesis: `shape_joint` succeeds if `output:activate_joint` exists and resources remain, yielding `output:shape_joint` for downstream product requirements.

## W01-012

The action `treat_core` was executed with the argument `work_order_id` from the opening context. It succeeded in all cases, adding `output:treat_core` to available outputs, consuming 1 work unit and 1 remaining call. Prerequisites included sufficient resources (work_units ≥ 1, remaining_calls ≥ 1) and no prior `output:treat_core` in the workpiece. Cases with existing `output:activate_joint` (e.g., R18, R19, R20) did not interfere, as `treat_core` required no prior processing. The immediate effect was consistent: `output:treat_core` added, with no removals or failures. Hypothesis: `treat_core` succeeds when resources are sufficient and no prior treatment exists, regardless of other outputs.

## W01-013

The action `tune_unit` was executed successfully, adding `output:tune_unit` to available_outputs. Prerequisites (unlisted but inferred from available_outputs) included sufficient work_units (decremented by 1) and remaining_calls (decremented by 1). No inventory conflicts or failures were recorded. The hypothesis: `tune_unit` requires only the presence of prior processing outputs (e.g., `output:form_core`, `output:treat_core`) and unspent resources to succeed, as all cases showed consistent addition of `output:tune_unit` without rejection.

## W01-014

The deliver action was executed with the required work_order_id, leveraging the presence of pre-established outputs (output:treat_core, output:form_core, output:activate_joint) and the submission tool 'deliver' to achieve publication acceptance. The operation succeeded without resource depletion, ending the work order while preserving remaining_calls (26) and work_units (19). Immediate effect: work_order_ended set to true, with no outputs removed from available_outputs. Prerequisites included the required_output 'delivered' and valid tool usage, confirmed by the feedback's correct_submission and task_success metrics.

## W01-015

The action 'finish_work_order' with target 'product-luma' or 'product-nova' succeeded when required outputs (e.g., treated core, formed core) were present in available_outputs, and the submission tool was correctly applied. Immediate effect: work_order_ended=true, operation_status=publication_accepted, remaining_calls decreased by 1, and no outputs were removed. Prerequisites included sufficient starting_stock (e.g., treated core present) and completion of all necessary processing steps. Resource costs: 4 work_units spent (cases R05-R10). Hypothesis: Publication acceptance depends on required_output being fully produced and submission tool used after all prerequisites are met, with no missing inventory or repeated operations.

## W01-016

The `deliver` action failed due to unmet product qualification criteria, as the required_output `delivered` was not confirmed. While available_outputs included `output:activate_joint`, `output:assemble_unit`, and others, the product likely lacked acceptance-rule compliance (e.g., missing `output:package_unit` or unverified quality). The counterexample shows that even with `package_unit` and `tune_unit` present, delivery could still fail, indicating these outputs are not sufficient for acceptance. Thus, the failure stems from incomplete processing or unmet quality standards, though exact prerequisites remain uncertain without explicit acceptance-rule validation.

## W01-017

The action `finish_work_order` failed for `product-luma` due to missing `output:assemble_unit`, but succeeded for `product-nova` when `output:assemble_unit` was present, contradicting the original hypothesis. Cross-feedback reveals that `product-nova` was accepted even with incomplete outputs in some cases, indicating product-specific acceptance rules. Required outputs vary by target: `product-luma` needs `assemble_unit`, while `product-nova` may require other outputs (e.g., `tune_unit`). Submission failures stem from unmet product-specific prerequisites, not universal missing outputs. The uncertainty lies in whether `product-nova` requires additional unlisted outputs beyond `assemble_unit`.
