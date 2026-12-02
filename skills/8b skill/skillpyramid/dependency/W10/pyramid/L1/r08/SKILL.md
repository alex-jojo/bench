---
name: dependency-w10-r08
description: |
  Provisional Skill: Product Delivery Workflow with Direct Tool Application
---

### Provisional Skill: Product Delivery Workflow with Direct Tool Application  
**Supported Rules**:  
- **Core Preparation**: `form_core` and `treat_core` are prerequisites for core-related outputs (already present in starting stock).  
- **Joint Processing**: `activate_joint` → `shape_joint` (sequential steps to prepare joints).  
- **Fixture Calibration**: `calibrate_bench` must precede `tune_unit` (observed in trajectory).  
- **Packaging**: `package_unit` requires all prior outputs (assembly, tuning, calibration).  
- **Delivery**: `deliver` is triggered when all required outputs (`assemble_unit`, `package_unit`, `calibrate_bench`, `tune_unit`, `shape_joint`, `activate_joint`) are available.  

**Applicability**:  
This sequence works for product delivery orders requiring all outputs in the acceptance rule. Starting stock includes `form_core`, `treat_core`, and `assemble_unit`, reducing required steps.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out reordering `calibrate_bench`/`tune_unit` or `activate_joint`/`shape_joint` (independent operations may be reordered).  
- **Missing Prerequisites**: If any step’s input is absent, the workflow fails (e.g., missing `calibrate_bench` would block `tune_unit`).  

**Cited Observations**:  
- `deliver` succeeded only after all 5 new required outputs were produced.  
- No irreversible failures occurred, but the trajectory does not test all possible step orders.  

**Note**: This skill assumes the target is a product delivery requiring all outputs; local orders may have different rules.

## Workflow
1. **[reuse skill: direct-tool-application | when: form_core is in starting_stock | provides: treat_core]**  
2. **[reuse skill: direct-tool-application | when: treat_core is in starting_stock | provides: treat_core]**  
3. **[reuse skill: direct-tool-application | when: activate_joint input is available | provides: activate_joint]**  
4. **[reuse skill: direct-tool-application | when: shape_joint input is available | provides: shape_joint]**  
5. **Run `calibrate_bench` to produce calibrated fixture**  
6. **Run `tune_unit` after calibration**  
7. **Run `package_unit` after all prior outputs are available**  
8. **Trigger `deliver` when all required outputs are in available_outputs**  

## Constraints / Guardrails
- The input for `direct-tool-application` must be explicitly present in `starting_stock`; otherwise, the tool cannot be applied directly.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `treat_core`, `activate_joint`, `shape_joint`).  
- If any prerequisite is missing, the workflow fails irreversibly.  
- Independent operations like `calibrate_bench`/`tune_unit` or `activate_joint`/`shape_joint` may be reordered.
