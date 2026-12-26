# Product-Solis Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly task to produce one qualified product-solis, leveraging pre-existing treated core output while completing required sequential steps.  

## Possible Strategies  
Follow sequential processing:  
1. Confirm availability of pre-treated core output  
2. Execute joint activation and shaping (if not already present)  
3. Assemble unit combining core and joint outputs  
4. Tune and package the unit  
5. Submit via finish_work_order when all acceptance criteria are met  

## Retrieved Lessons  
- **product-assembly-workflow**: Core/joint processing, assembly, tuning, packaging, and delivery require sequential execution with explicit dependencies.  
- **dependency-w04-r10**: Product assembly requires activate_joint → shape_joint → assemble_unit → tune_unit → package_unit sequence.  
- **dependency-w04-r01**: Treated core output is foundational but may require additional steps for final product qualification.  

## Execution Checklist  
1. **Inspect** to confirm `output:treat_core` is available in starting_stock (already present per task instruction).  
2. **Activate Joint** (`activate_joint`) to produce `output:activate_joint` (required prerequisite for shape_joint).  
3. **Shape Joint** (`shape_joint`) to produce `output:shape_joint` (required for assemble_unit).  
4. **Assemble Unit** (`assemble_unit`) to produce `output:assemble_unit` (combines core and joint outputs).  
5. **Tune Unit** (`tune_unit`) to produce `output:tune_unit` (finalizes unit specifications).  
6. **Package Unit** (`package_unit`) to produce `output:package_unit` (prepares for delivery).  
7. **Finish Work Order** (`finish_work_order`) when all required outputs (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.  

## Cautions  
- Avoid repeating single-use operations (e.g., re-running `treat_core` would scrap the workpiece).  
- Verify prerequisites before processing (e.g., `assemble_unit` requires both `output:treat_core` and `output:shape_joint`).  
- Prioritize resource efficiency: Use inspection to confirm outputs before proceeding.  

Current observations and environment feedback always override this skill.