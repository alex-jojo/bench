# Product Delivery Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized process pattern for product delivery, emphasizing sequential processing with prerequisite dependencies and final submission via legal tools.

## Possible Strategies
Use pre-existing treated core and formed core, combined with available shaped joint and activated joint, to assemble and tune the unit. Finalize with packaging and delivery.

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Prerequisite dependency ordering ensures all required outputs are available before submission.
- **dependency-w11-r09**: Pre-existing stock utilization avoids redundant processing steps (e.g., form_core is skipped as formed core is present).
- **dependency-w11-r02**: Processing sequence optimization ensures minimal calls by reusing available outputs.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the available formed core and shaped joint.  
2. **Tune Unit**: Run `tune_unit` on the assembled unit.  
3. **Package Unit**: Run `package_unit` on the tuned unit.  
4. **Deliver Product**: Use `deliver` only when all required outputs (`assemble_unit`, `package_unit`, etc.) are confirmed in `available_outputs`.  

**State Checks**:  
- Confirm `assemble_unit` output is generated before proceeding to `tune_unit`.  
- Ensure `package_unit` is executed after `tune_unit`.  
- Verify `deliver` is called only when all required outputs are present.  

## Cautions
- Avoid reprocessing already completed steps (e.g., `form_core` is skipped as formed core is present).  
- Ensure all required outputs are available before submission.  
- No reprocessing of completed operations (e.g., `assemble_unit` cannot be rerun).  

Current observations and environment feedback always override this skill.