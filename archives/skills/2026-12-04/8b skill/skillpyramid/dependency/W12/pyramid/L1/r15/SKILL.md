---
name: dependency-w12-r15
description: |
  Provisional Skill: Tuning-Station Output Dependency with Direct Calibration
---

### Provisional Skill: Tuning-Station Output Dependency with Direct Calibration  
**Purpose**  
Ensure `tune_unit` can execute by directly calibrating the bench before tuning, avoiding missing prerequisites.  

**When to Use**  
- When `tune_unit` requires `calibrate_bench` but it was skipped in the trajectory.  
- When direct execution of `calibrate_bench` is needed to satisfy prerequisites.  

**Inputs / Expected Context**  
- Starting stock must include tools like `treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint`.  
- `calibrate_bench` must be executed directly to satisfy `tune_unit`'s prerequisite.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: calibrate_bench required | provides: calibrated fixture]**  
   Execute `calibrate_bench` directly from starting stock to satisfy prerequisites.  
2. **Inspect** the workpiece to confirm `calibrate_bench` output is available.  
3. **Execute** `tune_unit` using the now-available `calibrate_bench` output.  
4. **Inspect again** to verify `tune_unit` output is produced.  
5. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `calibrate_bench` output is present via `inspect` before `tune_unit`.  
- Ensure `tune_unit` completes without missing prerequisites.  

**Constraints / Guardrails**  
- Requires direct execution of `calibrate_bench` to bypass missing steps.  
- Cannot be used if `calibrate_bench` is not in starting stock.  
- Must precede `tune_unit` in the workflow to satisfy dependencies.  

**Output**  
- The `tune_unit` output, contingent on successful `calibrate_bench` execution.
