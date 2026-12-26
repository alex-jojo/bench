# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product assembly and delivery through sequential tool execution with output dependencies, ensuring all required outputs are available before submission.  

## Possible Strategies  
1. **Core Processing**: Execute `form_core` → `treat_core` to prepare core components.  
2. **Joint Preparation**: Execute `shape_joint` → `activate_joint` to prepare joints.  
3. **Fixture Calibration**: Execute `calibrate_bench` to ensure fixture readiness.  
4. **Assembly**: Execute `assemble_unit` after validating core/joint prerequisites.  
5. **Packaging**: Execute `package_unit` after confirming `assemble_unit` output.  
6. **Delivery**: Submit via `deliver` when all required outputs are available.  

## Retrieved Lessons  
- **modular-manufacturing-workflow**: Confirms sequential execution of core, joint, assembly, calibration, and packaging steps with output dependencies.  
- **dependency-w01-r08**: Highlights that `calibrate_bench` and `assemble_unit` can be reordered if prerequisites are met.  
- **direct-tool-execution**: Ensures single-step tool execution for outputs like `form_core` or `shape_joint` when no prerequisites are required.  

## Execution Checklist  
1. **Form Core**: Execute `form_core` to produce `output:form_core`.  
2. **Treat Core**: Execute `treat_core` to produce `output:treat_core`.  
3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint`.  
4. **Activate Joint**: Execute `activate_joint` to produce `output:activate_joint`.  
5. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.  
6. **Assemble Unit**: Execute `assemble_unit` after confirming `output:form_core` and `output:shape_joint` are available.  
7. **Package Unit**: Execute `package_unit` after confirming `assemble_unit` output.  
8. **Deliver**: Use `deliver` tool only after all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `calibrate_bench`, `assemble_unit`, `package_unit`) are confirmed in `available_outputs`.  

## Cautions  
- Repeating any operation (e.g., re-running `form_core`) permanently scraps the workpiece.  
- Ensure `inspect` is used before critical steps to confirm resource availability and prerequisite outputs.  
- Do not assume `tune_unit` is required unless explicitly indicated by the product’s acceptance rules.  
- If `deliver` fails, verify all outputs are present and no steps were skipped.  

Current observations and environment feedback always override this skill.