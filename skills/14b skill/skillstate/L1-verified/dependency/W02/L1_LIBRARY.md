# L1 Skill Library

## W02-001

The action `assemble_unit` was attempted in multiple cases (R13, R14, R15) with varying starting stocks, but all resulted in `candidate_void` due to `missing_processing_prerequisite`. Pre-call inventory showed **available_outputs** included `output:treat_core` (R13, R14, R15), `output:activate_joint` (R14, R15), `output:form_core` (R14), and `output:calibrate_bench` (R13). However, **confirmed absences** of required prerequisites like `output:form_core` (R13, R15) and `output:calibrate_bench` (R14, R15) likely caused the failure. The immediate effect included: **removed** `output:assemble_unit` (unproduced), **added** `candidate_voided: true`, **depleted** `work_units` by 1, and **ended** the work order. Resource costs were minimal (1 work unit, 1 call). The hypothesis: `assemble_unit` requires **all** of `output:form_core`, `output:calibrate_bench`, and `output:treat_core` (or similar dependencies) to succeed, which were **not universally present** in the starting_stock.

## W02-002

The action `form_core` was executed with work_order_id `w01-suite-W02-training-R11`. The immediate effect was `candidate_void`, with the workpiece scrapped due to `missing_processing_prerequisite`. Before the call, available_outputs included `output:activate_joint`, `output:calibrate_bench`, and `output:shape_joint`. The required output `output:form_core` was not produced. Resource costs: 1 work unit spent, 1 remaining_call consumed. The hypothesis is that the form_core operation required an unlisted prerequisite (e.g., a pre-treated core or a specific sequence of steps) that was not met, despite available_outputs containing relevant outputs.

## W02-003

The failure of `package_unit` was due to missing prerequisites `assemble_unit` and `tune_unit`, as evidenced by the counterexample where their presence allowed successful packaging. The initial hypothesis aligns with this, as the absence of these outputs in the first case caused the failure, while their inclusion in the counterexample enabled completion. No other prerequisites are confirmed, though unobserved cases remain open. The required outputs for `package_unit` are `assemble_unit` and `tune_unit`, which must be present in `available_outputs` before the call. The status `candidate_void` indicates incomplete processing, and the failure to add `output:package_unit` confirms the prerequisite dependency. The revised rule is consistent with both the failure and the counterexample, leaving uncertainty about additional untested dependencies.

## W02-004

The action 'shape_joint' was attempted with work_order_id 'w01-suite-W02-training-R12', but it resulted in 'candidate_void' due to a missing processing prerequisite. The available outputs before the call included 'output:calibrate_bench', 'output:form_core', and 'output:treat_core', but the operation failed because the required inputs for 'shape_joint' were not fully met. The feedback indicates a 'missing_processing_prerequisite' as the terminal cause, suggesting that even though 'output:treat_core' was present (per starting_stock), other necessary inputs or prior steps (like calibration or forming) were incomplete or improperly executed. The immediate effect was a reduction in remaining calls and work units, and the work order ended with 'candidate_voided' status. The hypothesis is that the 'shape_joint' operation required an input not confirmed in the available outputs, leading to the failure.

## W02-005

The action `tune_unit` was attempted with work_order_id `w01-suite-W02-training-R16`, but failed due to a missing processing prerequisite. The immediate effect was `candidate_void`, ending the work order and scrapping the workpiece. Pre-call inventory included `output:activate_joint`, `output:treat_core`, and others, yet `tune_unit` required an unmet dependency (e.g., unprocessed `assemble_unit` or `package_unit`). The hypothesis is that `tune_unit` depends on an output not present in the available_stock, despite `output:treat_core` and `output:activate_joint` being available. This aligns with the feedback indicating `terminal_cause: missing_processing_prerequisite` and `scrapped: true`.

## W02-006

```markdown
### Skill Analysis: `activate_joint` Action

**Action**: `activate_joint` with arguments `{"work_order_id": "<work_order_id>"}`

**Immediate Effect**: 
- **Added Outputs**: `output:activate_joint`
- **Resource Costs**: 
  - `remaining_calls` decreased by 1
  - `work_units` decreased by 1
- **Operation Status**: `processing_completed`

**Prerequisites**: 
- No prior activation of the joint (no `output:activate_joint` in starting_stock)
- Sufficient resources (`work_units` ≥ 1, `remaining_calls` ≥ 1)

**Hypothesis**: 
The `activate_joint` action succeeds when the workpiece has not previously produced `output:activate_joint` and has at least 1 work unit and 1 remaining call. The presence of other outputs (e.g., `output:treat_core`, `output:form_core`) does not affect this action's success. The operation status `processing_completed` is consistent across all cases where the action was called, confirming its reliability under these conditions.
```

## W02-007

The action **assemble_unit** was executed across multiple cases (R05-R20), producing **output:assemble_unit** and adding it to `available_outputs`. Each case consumed 1 work unit and 1 remaining call, with no failures reported. The operation succeeded when required inputs (e.g., `treat_core`, `form_core`, `calibrate_bench`) were present in starting_stock, as confirmed by pre-call inventory. The hypothesis: **assemble_unit** requires at least one of the listed core/treatment/fixture outputs (`treat_core`, `form_core`, `calibrate_bench`, `activate_joint`) to be present in starting_stock for successful execution. Resource costs were consistent (1 work unit, 1 call), and outputs were added without conflicts. No evidence of missing prerequisites or repeated operations.

## W02-008

The action `calibrate_bench` consistently produces `output:calibrate_bench` upon successful execution, consuming 1 work unit and 1 remaining call. Prerequisites include at least 1 work unit and 1 remaining call, with no direct dependency on prior outputs beyond starting_stock. The operation succeeds regardless of existing `available_outputs`, as long as resources are sufficient. Immediate effect: `output:calibrate_bench` is added to `available_outputs`, `work_units` decreases by 1, and `remaining_calls` decreases by 1. Hypothesis: `calibrate_bench` requires ≥1 work unit and ≥1 remaining call to succeed, with no other mandatory prerequisites.

## W02-009

The action 'form_core' was executed with the work_order_id specified in the opening context. The immediate effect was adding 'output:form_core' to available_outputs, decrementing work_units by 1, and remaining_calls by 1. Prerequisites included a valid workpiece state (not voided) and the form_core tool being available. The operation succeeded across all cases, suggesting that no specific input outputs were required beyond the initial stock and tool availability. Resource costs were consistent: 1 work unit and 1 call consumed. The hypothesis is that 'form_core' can be executed whenever the tool is accessible and the workpiece is unscrapped, regardless of prior outputs, as the action completed without failure in all instances.

## W02-010

The `package_unit` action was executed successfully, consuming one work unit and one remaining call. Pre-call inventory confirmed the presence of required inputs (e.g., `output:form_core`, `output:treat_core`, `output:activate_joint`). The operation produced `output:package_unit`, added to available outputs, and did not trigger irreversible failure. Resource costs: work_units (20 → 19), remaining_calls (28 → 27). Hypothesis: The success depends on pre-existing required outputs (`output:form_core`, `output:treat_core`, `output:activate_joint`) and sufficient work_units (≥1). No missing prerequisites were detected, and the operation status (`processing_completed`) aligns with the observed output addition.

## W02-011

The action `shape_joint` requires `output:activate_joint` as a direct prerequisite. All 14 successful executions of `shape_joint` had `output:activate_joint` present in available outputs, while the single counterexample showed failure when it was absent, confirming necessity. No other prerequisites are indicated in the evidence. The operation consumes 1 work unit and 1 call, adding `output:shape_joint` upon completion. This conclusion is fully supported by consistent cases and directly contradicted by the counterexample where the prerequisite was missing.

## W02-012

The action `treat_core` was executed with the argument `work_order_id` set to the respective case-specific value (e.g., `w01-suite-W02-training-R01`). **Prerequisites**: The workpiece had no prior `output:treat_core` and sufficient resources (`work_units` ≥ 1, `remaining_calls` ≥ 1). **Immediate effect**: `output:treat_core` was added to `available_outputs`, `work_units` decreased by 1, and `remaining_calls` decreased by 1. The operation status was `processing_completed` in all cases. For deliverables requiring `output:treat_core` (e.g., `R01`), subsequent `inspect` and `finish_work_order` confirmed acceptance (`publication_accepted`). Cases with pre-existing outputs (e.g., `R15`, `R18`) retained prior items while adding `output:treat_core`. No failures occurred, as prerequisites were met in all instances.

## W02-013

The action `tune_unit` was executed successfully across all cases, adding `output:tune_unit` to available_outputs while consuming 1 work unit and 1 remaining call. Pre-call inventory consistently included foundational outputs like `output:form_core`, `output:treat_core`, and `output:activate_joint` (case-dependent), but none explicitly required `output:tune_unit` as a prerequisite. The hypothesis: `tune_unit` requires only base processing outputs (e.g., `form_core`, `treat_core`) and no prior tuning output, as all cases succeeded with varying starting_stock configurations. Immediate effect: `output:tune_unit` added, `work_units` decreased by 1, `remaining_calls` decreased by 1.

## W02-014

The action 'deliver' was executed with work_order_id 'w01-suite-W02-training-R08', targeting the required_output 'delivered'. Prerequisites included available outputs: 'output:treat_core', 'output:activate_joint', 'output:form_core', and others. Immediate effect: 'publication_accepted', ending the work_order and reducing remaining_calls by 1. Resource costs: no work_units spent. Submission succeeded as all required outputs were present, meeting the product delivery target.

## W02-015

The action `finish_work_order` was successfully executed in all cases, submitting the required product (`product-luma` or `product-nova`) for acceptance. Prerequisites included completing all necessary processing steps (e.g., `form_core`, `treat_core`, `calibrate_bench`, etc.) to ensure the required outputs were present in `available_outputs`. The immediate effect was `publication_accepted`, ending the work order and decrementing `remaining_calls` by 1. Resource costs were negligible (0 work units). The hypothesis: successful submission relied on the presence of all required outputs in `available_outputs` and correct use of the `finish_work_order` tool, confirmed by the observed `operation_status` and state transitions.

## W02-016

The action `deliver` was attempted with work_order_id `w01-suite-W02-training-R20`, but failed with `publication_rejected`. Prerequisites included available outputs: `output:activate_joint` (from starting_stock), and others (`assemble_unit`, `calibrate_bench`, `form_core`, `shape_joint`, `treat_core`, `tune_unit`) listed as present in `available_outputs` before the call. However, the required_output `delivered` likely demanded all processing steps (e.g., `tune_unit` missing) or compliance with hidden acceptance rules. Immediate effect: `publication_rejected`, with `work_order_ended` set to `true` and `remaining_calls` reduced by 1. Resource costs: 6 work_units spent, 18 remaining. Hypothesis: The failure stemmed from incomplete processing (e.g., missing `tune_unit`) or unmet hidden acceptance criteria, as `new_required_outputs_total` (7) exceeded `new_required_outputs_completed` (6).

## W02-017

The action `finish_work_order` was attempted with the argument `work_order_id` set to `w01-suite-W02-training-R18` and `w01-suite-W02-training-R19`, but resulted in `publication_rejected`. The immediate effect removed `output:activate_joint`, `output:calibrate_bench`, `output:form_core`, `output:shape_joint`, and `output:treat_core` from `available_outputs` (in R18) or also `output:assemble_unit` (in R19), while marking `work_order_ended` as true. The prerequisite failure stemmed from incomplete required outputs (`product-luma`/`product-nova`) despite available intermediate processing steps. The hypothesis: submission failed due to missing final product outputs, as `finish_work_order` requires all acceptance rules for the target product to be satisfied, which were unmet here.
