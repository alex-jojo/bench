---
name: dependency-w08-r20
description: |
  Provisional Skill: **Direct Submission for Pre-existing Required Outputs**
---

### Provisional Skill: **Direct Submission for Pre-existing Required Outputs**

**Supported Rules & Applicability**  
- If the `required_output` (e.g., `output:treat_core`) is explicitly stated to be present in `starting_stock`, **no processing is required**.  
- The `inspect` tool confirms available outputs, and submission via `finish_work_order` should be used immediately if the target is already present.  

**Observations from Trajectory R20**  
- The `starting_stock` explicitly states `output:treat_core` is present.  
- Attempting to process `form_core` and `treat_core` led to irreversible failure (`candidate_void`) and scrapping the workpiece.  
- The `inspect` step after `form_core` showed both `output:form_core` and `output:treat_core` as available, but processing `treat_core` was invalid.  

**Untested Possibility vs. Ruled-Out Cases**  
- **Ruled out**: Processing steps (e.g., `form_core`, `treat_core`) are unnecessary when the target output is already present.  
- **Untested**: Whether the pre-existing `output:treat_core` in `starting_stock` meets acceptance rules (e.g., validity, completeness).  

**Alternative Explanations Preserved**  
- The `starting_stock` might contain invalid or incomplete outputs (e.g., `output:treat_core` not meeting acceptance criteria). However, the evidence does not confirm this.  

**Actionable Insight**  
Prioritize `inspect` to verify pre-existing outputs, then use `finish_work_order` directly if the target is already available. Avoid redundant processing that triggers irreversible failure.

# Calibrate Bench (Reused Prerequisite)

## Purpose
Reuse the `calibrate-bench` skill to ensure the workpiece has a prerequisite calibrated fixture output (`output:calibrate_bench`) before proceeding with any dependent operations.

## When to Use
When the workpiece requires a calibrated fixture as a prerequisite for subsequent processing steps (e.g., `form_core`, `tune_unit`) or when the target is to directly produce `output:calibrate_bench`.

## Inputs / Expected Context
- [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
- No prior processing steps required (can be executed independently).
- Workpiece must have sufficient work units to complete the calibration operation.

## Workflow
1. Reuse the `calibrate-bench` skill to ensure `output:calibrate_bench` is available.
2. Confirm the output `output:calibrate_bench` is generated via inspection.

## Verification
- The `inspect` tool confirms `output:calibrate_bench` is available in `available_outputs`.
- No errors or missing prerequisites are reported during calibration.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece.
- Calibration must be completed before any dependent operations (e.g., `form_core`, `tune_unit`).

## Output
- `output:calibrate_bench` (the calibrated fixture output).
