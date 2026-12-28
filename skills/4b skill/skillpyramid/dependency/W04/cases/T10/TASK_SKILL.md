# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential product validation workflow to produce and deliver a qualified product, leveraging pre-supplied starting stock and available resources.

## Possible Strategies
1. Process the treated core into a formed core using `form_core`.  
2. Calibrate the bench using `calibrate_bench`.  
3. Shape the joint using `shape_joint`.  
4. Activate the joint using `activate_joint`.  
5. Assemble the unit using `assemble_unit`.  
6. Tune the unit using `tune_unit`.  
7. Package the unit using `package_unit`.  
8. Submit the final product for delivery via `deliver`.  

## Retrieved Lessons
- **Sequential dependency chains**: Follow the order of `form_core` → `calibrate_bench` → `shape_joint` → `activate_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
- **Pre-supplied inputs**: Use `treated_core` (already present) as input for `form_core`.  
- **Required outputs**: Ensure all intermediate outputs (`form_core`, `calibrate_bench`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are generated.  

## Execution Checklist
1. **form_core**: Run the core-forming station to produce `form_core` (requires `treated_core`).  
2. **calibrate_bench**: Run fixture calibration to produce `calibrate_bench`.  
3. **shape_joint**: Run the joint-shaping station to produce `shape_joint` (requires `form_core`).  
4. **activate_joint**: Run the joint-activation station to produce `activate_joint` (requires `shape_joint`).  
5. **assemble_unit**: Run the assembly station to produce `assemble_unit` (requires `activate_joint` and `form_core`).  
6. **tune_unit**: Run the tuning station to produce `tune_unit` (requires `assemble_unit`).  
7. **package_unit**: Run the packaging station to produce `package_unit` (requires `tune_unit`).  
8. **deliver**: Submit the final product for delivery acceptance.  

## Cautions
- **Resource constraints**: Each processing step consumes 1 work unit. Ensure sufficient work units (24 available) for all steps.  
- **Irreversible steps**: Once a processing tool is used, it cannot be reused. Do not skip steps, as missing prerequisites will fail the workflow.  
- **Pre-supplied inputs**: Only use `treated_core` for `form_core`; other steps (e.g., `calibrate_bench`, `tune_unit`) are mandatory.  
- **Final submission**: Use `deliver` only when all required outputs (`form_core`, `calibrate_bench`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  

Current observations and environment feedback always override this skill.