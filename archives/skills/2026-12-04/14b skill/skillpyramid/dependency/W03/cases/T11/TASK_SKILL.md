# Product Delivery with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver a qualified product by validating prerequisites, completing missing processing steps (e.g., shaping joints, assembling units), and submitting via the `deliver` tool.  

## Possible Strategies  
1. Validate starting_stock contains required preprocessed outputs (e.g., treated core, activated joint).  
2. Execute missing processing steps in the correct sequence (e.g., `shape_joint` → `assemble_unit`).  
3. Submit via `deliver` after all required outputs are present in `available_outputs`.  

## Retrieved Lessons  
- **prerequisite-validation-for-processing-steps**: Validate dependencies before executing any processing step to avoid irreversible workpiece scrapping.  
- **dependency-w03-r10**: For product qualification, `activate_joint` → `shape_joint` → `assemble_unit` is a required sequence.  
- **dependency-w03-r02**: If core outputs are missing from starting_stock, validate prerequisites before executing `form_core`.  

## Execution Checklist  
1. **Inspect** to confirm `available_outputs` and `starting_stock` contents.  
2. **Validate prerequisites** for `shape_joint` using [reuse skill: prerequisite-validation-for-processing-steps].  
3. Execute `shape_joint` to produce `output:shape_joint` (costs 1 work unit).  
4. **Validate prerequisites** for `assemble_unit` using [reuse skill: prerequisite-validation-for-processing-steps].  
5. Execute `assemble_unit` to produce the qualified product (costs 1 work unit).  
6. Confirm `available_outputs` includes the qualified product.  
7. Submit via `deliver` to finalize the work order.  

## Cautions  
- Repeating completed operations (e.g., re-running `shape_joint`) will permanently scrap the workpiece.  
- Ensure all prerequisites are explicitly validated before executing processing steps.  
- Monitor `work_units` to avoid failed processing attempts (minimum 2 units required for `shape_joint` and `assemble_unit`).  
- If `assemble_unit` fails, inspect `episode_completed_operations` to diagnose missing dependencies.  

Current observations and environment feedback always override this skill.