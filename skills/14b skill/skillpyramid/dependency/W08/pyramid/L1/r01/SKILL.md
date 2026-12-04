---
name: dependency-w08-r01
description: |
  Treated Core Production with Calibration Reuse
---

### Treated Core Production with Calibration Reuse

**Supported Rule:**  
The `treat_core` operation is required to generate the `output:treat_core` when it is the sole target of the work order. This is confirmed by the trajectory where `treat_core` was executed once, producing the required output, followed by successful submission via `finish_work_order`. Calibration is explicitly required as a prerequisite through the shared `calibrate-bench` operation.

**Applicability:**  
- **Inputs:** Requires `output:calibrate_bench` as a prerequisite (via reuse reference) in extended workflows.  
- **Output:** Directly satisfies the target `output:treat_core` without requiring additional processing steps beyond calibration.  
- **Submission:** `finish_work_order` is used to submit the completed output, as specified in the work order.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `treat_core` depends on prior operations (e.g., `form_core`) in other scenarios. The evidence here does not rule out such dependencies.  
- **Alternative Explanations:** The trajectory does not confirm if `treat_core` could fail or require adjustments (e.g., recalibration). The success here may not generalize to cases with defective starting materials or environmental constraints.  

**Observations:**  
- The trajectory shows `treat_core` as a standalone operation that completes the target.  
- No other operations (e.g., `inspect`, `assemble_unit`) were needed for this specific goal.  
- The evidence rules out the need for intermediate steps like `form_core` in this instance.  

**Preserved Alternatives:**  
Other workflows (e.g., involving `form_core` → `treat_core`) may be valid for different starting conditions or acceptance rules. This skill applies only to cases where `output:treat_core` is the direct target with no prior processing requirements beyond calibration.

## Workflow
1. [reuse skill: calibrate-bench | when: calibration required before treatment | provides: output:calibrate_bench]
2. Run the `treat_core` tool.
3. Confirm the output `output:treat_core` is generated via inspection.

## Verification
- The `inspect` tool confirms `output:treat_core` is available in `available_outputs`.
- No errors or missing prerequisites are reported during treatment.
- If calibration was reused, `output:calibrate_bench` must be present in `available_outputs` before `treat_core` execution.

## Inputs / Expected Context
- Requires `output:calibrate_bench` via [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
- Workpiece must have sufficient work units to complete the `treat_core` operation.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece.
- Calibration must be completed before `treat_core` execution.
