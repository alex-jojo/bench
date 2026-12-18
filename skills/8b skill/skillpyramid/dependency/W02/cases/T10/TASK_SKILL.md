# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by completing all required core processing steps when the treated core is already present in starting stock.

## Possible Strategies
1. Confirm the treated core is present in starting stock.
2. Form the core using the treated core output.
3. Activate and shape the joint using the formed core.
4. Calibrate the bench for alignment.
5. Assemble the unit with the formed core and shaped joint.
6. Tune the unit for final adjustments.
7. Package the assembled unit.
8. Submit the product for delivery acceptance.

## Retrieved Lessons
- **Dependency-w02-r02**: Form the core (`form_core`) when the treated core is available in starting stock.
- **Dependency-w02-r09**: Sequential processing requires `form_core` before joint operations (`activate_joint`, `shape_joint`).
- **Dependency-w02-r08**: Delivery workflow requires `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` in sequence.
- **Dependency-w02-r19**: Product acceptance requires all core processing outputs (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`).

## Execution Checklist
1. **Check Treated Core**: Confirm `output:treat_core` is present in starting stock.  
2. **Form Core**: Execute `form_core` (requires `output:treat_core`).  
3. **Activate Joint**: Run `activate_joint` (requires `output:form_core`).  
4. **Shape Joint**: Run `shape_joint` (requires `output:activate_joint`).  
5. **Calibrate Bench**: Execute `calibrate_bench` (no prerequisites beyond starting stock).  
6. **Assemble Unit**: Run `assemble_unit` (requires `output:form_core` and `output:shape_joint`).  
7. **Tune Unit**: Execute `tune_unit` (no prerequisites beyond starting stock).  
8. **Package Unit**: Run `package_unit` (requires `output:assemble_unit` and `output:tune_unit`).  
9. **Deliver**: Submit via `deliver` (requires all core outputs and `output:treat_core`).  

## Cautions
- **Prerequisite Order**: Skipping `form_core` or joint activation steps will fail due to missing inputs.  
- **Work Units**: Ensure 24 work units are available for processing (24 units allocated in starting stock).  
- **Submission Validity**: `deliver` is valid only after all core processing outputs are completed.  
- **No Redundancy**: Avoid repeating steps or skipping inspections, as this may trigger irreversible failures.  

Current observations and environment feedback always override this skill.