---
name: dependency-w10-r13
description: |
  Provisional Skill: Assembly-Station Output Prerequisites
---

### Provisional Skill: Assembly-Station Output Prerequisites  
**Supported Rules**:  
- To produce `output:assemble_unit`, the following must be completed:  
  - `form_core` (formed core)  
  - `shape_joint` (shaped joint)  
  - `treat_core` (treated core)  

**Observations**:  
- The trajectory failed at step 4 (`assemble_unit`) due to a **missing_processing_prerequisite**, confirming that `form_core` is a required input.  
- The sequence `activate_joint` → `shape_joint` → `treat_core` was executed but insufficient for `assemble_unit`, indicating that `form_core` is an untested but necessary step.  

**Unresolved Cases**:  
- The role of `calibrate_bench` (calibrated fixture) or `tune_unit` (tuning-station output) remains undetermined. These could be independent operations or prerequisites for other steps, but the evidence does not confirm their necessity for `assemble_unit`.  
- The failure does not rule out alternative paths (e.g., using `activate_joint` instead of `form_core`), but the observed outcome supports the need for `form_core` in this context.  

**Caveats**:  
- This skill applies to the recorded conditions of the instance and cannot establish a universal rule.  
- Subsequent tasks may require additional steps or tools not inferred here.

## Workflow
1. **[reuse skill: direct-tool-application | when: form_core is available in starting_stock | provides: formed core]**  
2. **[reuse skill: direct-tool-application | when: shape_joint is available in starting_stock | provides: shaped joint]**  
3. **[reuse skill: direct-tool-application | when: treat_core is available in starting_stock | provides: treated core]**  
4. **Inspect** to confirm all three outputs (`form_core`, `shape_joint`, `treat_core`) are in `available_outputs`.  
5. **Run assemble_unit** to produce `output:assemble_unit`.  
6. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.

## Verification  
- Confirm `form_core`, `shape_joint`, and `treat_core` appear in `available_outputs` after execution.  
- Ensure no missing prerequisites (e.g., `calibrate_bench` for `form_core`) are required for the tool.  

## Constraints / Guardrails  
- The inputs for `form_core`, `shape_joint`, and `treat_core` must be explicitly present in `starting_stock`; otherwise, the tools cannot be applied directly.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `form_core`, `shape_joint`, `treat_core`).
