# Product Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-existing treated_core and formed_core outputs, followed by delivery via the deliver tool.

## Possible Strategies
1. **Joint Processing**: Use `shape_joint` to generate shaped_joint from formed_core.  
2. **Activation**: Run `activate_joint` to produce activated_joint.  
3. **Assembly**: Execute `assemble_unit` to integrate core and joint components.  
4. **Tuning**: Apply `tune_unit` to finalize product adjustments.  
5. **Packaging**: Use `package_unit` with treated_core and assembled_unit.  
6. **Delivery**: Submit the product via `deliver` when all outputs are validated.  

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution and output validation are critical.  
- **dependency-w06-r09**: The validated path includes `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`, followed by `deliver`.  
- **dependency-w06-r16**: Ensure all prerequisites are met; missing inputs will scrap the workpiece.  

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` (requires formed_core from starting stock).  
2. **Activate Joint**: Run `activate_joint` (requires shaped_joint from step 1).  
3. **Assemble Unit**: Run `assemble_unit` (requires activated_joint and shaped_joint).  
4. **Tune Unit**: Run `tune_unit` (requires assembled_unit).  
5. **Package Unit**: Run `package_unit` (requires treated_core from starting stock and assembled_unit).  
6. **Deliver**: Use `deliver` only when all outputs (`assemble_unit`, `package_unit`) are in `available_outputs`.  

## Cautions
- **Resource Management**: Allocate work units efficiently to avoid exhaustion.  
- **Prerequisite Checks**: Missing inputs (e.g., calibration, intermediate outputs) will permanently scrap the workpiece.  
- **Order Dependency**: Steps must follow the sequence defined by the acceptance rules.  
- **System Constraints**: If `tune_unit` fails, verify hidden dependencies (e.g., calibration) not explicitly listed.  

Current observations and environment feedback always override this skill.