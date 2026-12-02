---
name: dependency-w10-r09
description: |
  Provisional Skill: Sequential Processing for Product Delivery
---

### Provisional Skill: Sequential Processing for Product Delivery  
**Supported Rules**:  
1. **Core Formation First**: `form_core` must precede `assemble_unit` and `tune_unit` to ensure a formed core is available for assembly and tuning.  
2. **Joint Preparation**: `shape_joint` must follow `form_core` to produce a shaped joint, which is a prerequisite for `assemble_unit`.  
3. **Calibration Dependency**: `calibrate_bench` is required before `tune_unit` to ensure the tuning station operates correctly.  
4. **Packaging Final Step**: `package_unit` must occur before `deliver` to meet delivery acceptance rules.  
5. **Starting Stock Prerequisites**: `activate_joint` and `treat_core` are pre-supplied and do not require additional processing.  

**Observations**:  
- The trajectory successfully completes all steps in 7 calls, confirming the sequence is valid for this instance.  
- `calibrate_bench` was executed, but its necessity is not universally proven—alternative paths might omit it if calibration is redundant.  
- `assemble_unit` and `tune_unit` depend on prior outputs (`form_core`, `shape_joint`, `calibrate_bench`), which were all completed.  

**Unresolved Cases**:  
- **Calibration Optional?**: While `calibrate_bench` was used here, the evidence does not rule out scenarios where calibration is skipped if the tuning station is pre-calibrated.  
- **Alternative Orders**: Steps like `tune_unit` could theoretically precede `calibrate_bench` if dependencies are met, but this trajectory enforces calibration first.  

**Caveat**: This sequence works for the given conditions but cannot be generalized as an absolute rule. Other configurations may vary based on starting stock or tool dependencies.

**Workflow**  
1. **Inspect** to confirm `activate_joint` and `treat_core` are in `starting_stock`.  
2. [reuse skill: direct-tool-application | when: activate_joint in starting_stock | provides: activate_joint output]  
3. [reuse skill: direct-tool-application | when: treat_core in starting_stock | provides: treat_core output]  
4. **Run `form_core`** to produce the formed core.  
5. **Run `shape_joint`** to produce the shaped joint.  
6. **Run `assemble_unit`** using `form_core` and `shape_joint` outputs.  
7. **Run `calibrate_bench`** to ensure tuning station readiness.  
8. **Run `tune_unit`** using `assemble_unit` output and calibration.  
9. **Run `package_unit`** to prepare for delivery.  
10. **Deliver** the packaged unit via `deliver` or `finish_work_order` for local targets.  

**Verification**  
- Confirm `activate_joint` and `treat_core` outputs are in `available_outputs` after direct-tool-application.  
- Validate `form_core`, `shape_joint`, and `calibrate_bench` outputs are present before dependent steps.  
- Ensure all required inputs for `assemble_unit`, `tune_unit`, and `package_unit` are available.  

**Constraints / Guardrails**  
- Direct-tool-application only applies when inputs are confirmed in `starting_stock`.  
- `form_core` and `shape_joint` cannot be skipped if their outputs are required by downstream steps.  
- `calibrate_bench` remains mandatory for `tune_unit` unless pre-calibrated state is explicitly verified.  
- Single-use: Repeating any operation after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `treat_core`, `activate_joint`, `shape_joint`).  

**Output**  
A fully assembled, calibrated, and packaged product ready for delivery or local completion.
