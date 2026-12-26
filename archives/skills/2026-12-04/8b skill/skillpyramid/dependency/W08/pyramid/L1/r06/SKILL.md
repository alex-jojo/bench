---
name: dependency-w08-r06
description: |
  Calibrated Fixture Output Workflow with Reused Treat Core
---

### Provisional Skill: Calibrated Fixture Output Workflow with Reused Treat Core  
**Supported Rules:**  
- To achieve the target `output:calibrate_bench`, the sequence **`treat_core` → `shape_joint` → `assemble_unit` → `calibrate_bench`** must be executed, followed by `finish_work_order`.  
- The starting stock includes `output:activate_joint`, `output:form_core`, and `output:treat_core`, which are prerequisites for intermediate steps but not directly required for calibration.  
- The `finish_work_order` tool is valid for submission when all required outputs (`output:calibrate_bench`) are available.  

**Observations Establish:**  
- The trajectory confirms that `shape_joint` and `assemble_unit` generate outputs necessary for the calibration process, even though their direct dependency on `calibrate_bench` is unspecified.  
- The calibration step (`calibrate_bench`) completes the required output, fulfilling the work order’s target.  

**Untested Possibilities:**  
- Alternative step orders (e.g., `tune_unit` before `assemble_unit`) may or may not work, but this case does not provide evidence to confirm or refute them.  
- The role of `output:activate_joint`, `output:form_core`, and `output:treat_core` in the calibration process remains unexplored.  

**Evidence Rules Out:**  
- Reordering steps (e.g., `calibrate_bench` before `shape_joint`) would fail due to missing prerequisites, as the trajectory’s success depends on the observed sequence.  
- Using `deliver` instead of `finish_work_order` would be invalid, as the latter is explicitly tied to the local target `output:calibrate_bench`.  

**Unresolved Cases:**  
- Whether `assemble_unit` or `tune_unit` is strictly necessary for calibration.  
- If other combinations of tools (e.g., `package_unit`) could achieve the same result.  

This skill applies to cases where the target is `output:calibrate_bench` and the starting stock includes the specified pre-existing outputs.

## Workflow
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
3. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
4. [reuse skill: dependency-w08-r01 | when: calibrate_bench required | provides: calibrate_bench]  
5. Inspect available_outputs to confirm `output:calibrate_bench` is present.  
6. Submit via `finish_work_order` to complete the work order.
