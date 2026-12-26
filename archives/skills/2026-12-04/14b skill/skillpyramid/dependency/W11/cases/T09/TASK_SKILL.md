# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-product-delivery: Generate all required outputs (form_core, treat_core, shape_joint, activate_joint, assemble_unit, tune_unit, package_unit) and deliver the product via the `deliver` tool.  

## Possible Strategies  
Follow a sequential workflow:  
1. Validate prerequisites for core formation.  
2. Execute core formation and treatment.  
3. Shape and activate joints.  
4. Assemble the unit.  
5. Tune and package the final product.  
6. Confirm all required outputs via inspection.  
7. Submit for delivery.  

## Retrieved Lessons  
- **Prerequisite validation** (from `validate-processing-prerequisites`): Always confirm required inputs are present in `available_outputs` before executing a processing step.  
- **Calibration dependency** (from `dependency-w11-r06`): Ensure calibration is completed before steps requiring a calibrated fixture.  
- **Core treatment sequence** (from `dependency-w11-r01`): Validate starting_stock is empty before executing `treat_core`.  
- **Product delivery validation** (from `dependency-w11-r08`): Confirm all acceptance-rule outputs are explicitly present in `available_outputs` before submission.  

## Execution Checklist  
1. **Inspect** the workpiece to confirm `starting_stock` has no prior processing.  
2. **Form core** (`form_core`) if not already present in `available_outputs`.  
3. **Treat core** (`treat_core`) only if `form_core` is confirmed in `available_outputs`.  
4. **Shape joint** (`shape_joint`) and **activate joint** (`activate_joint`) sequentially.  
5. **Assemble unit** (`assemble_unit`) only if `form_core` and `treat_core` are confirmed.  
6. **Tune unit** (`tune_unit`) and **package unit** (`package_unit`) in sequence.  
7. **Inspect** again to verify all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are explicitly listed in `available_outputs`.  
8. **Deliver** the product using the `deliver` tool only if all outputs are confirmed.  

## Cautions  
- **Single-use processing**: Repeating a completed operation (e.g., `form_core` after `output:form_core` exists) will irreversibly scrap the workpiece.  
- **Prerequisite dependencies**: Do not execute `assemble_unit` without confirming `form_core` and `treat_core` are present.  
- **Work unit constraints**: Monitor resource consumption to avoid failed operations due to insufficient work_units.  
- **Starting_stock assumptions**: Do not assume pre-existing outputs; always validate via `inspect`.  

Current observations and environment feedback always override this skill.