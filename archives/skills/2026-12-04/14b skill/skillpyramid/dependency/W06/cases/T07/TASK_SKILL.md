# Product-Vela Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble and qualify a product-vela by completing required post-processing steps (shaping, calibration, assembly, tuning, packaging) using pre-existing treated/core components.  

## Possible Strategies  
Leverage pre-existing `treat_core`, `form_core`, and `activate_joint` outputs to minimize processing steps. Execute sequential operations: `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`, then submit via `finish_work_order`.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Confirms that `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` are critical for product qualification.  
- **dependency-w06-r19**: Highlights that prior attempts failed due to incomplete outputs (e.g., missing `package_unit` or `tune_unit`).  
- **dependency-w06-r06**: Validates that `shape_joint` and `calibrate_bench` are mandatory for product-vela acceptance.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `treat_core`, `form_core`, and `activate_joint` are present (already confirmed in initial observation).  
2. **Shape Joint**: Execute `shape_joint` (requires `activate_joint`).  
3. **Calibrate Bench**: Execute `calibrate_bench` (no prerequisites).  
4. **Assemble Unit**: Execute `assemble_unit` (requires `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`).  
5. **Tune Unit**: Execute `tune_unit` (requires `assemble_unit`).  
6. **Package Unit**: Execute `package_unit` (requires `tune_unit`).  
7. **Submit**: Use `finish_work_order` after all outputs (`shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  

## Cautions  
- Avoid reprocessing already completed steps (e.g., `treat_core`, `form_core`, `activate_joint`).  
- Ensure sufficient work units (24 available; 5 steps will consume 5 units).  
- Verify `assemble_unit` succeeds before proceeding to `tune_unit` or `package_unit`.  
- If `finish_work_order` fails, inspect `available_outputs` to identify missing prerequisites.  

Current observations and environment feedback always override this skill.