# Produce Product-Luma

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package a product-luma using pre-supplied components and minimal tool calls.

## Possible Strategies
1. Use pre-supplied formed core and activated joint to assemble the unit.  
2. Package the assembled unit using the packaging station.  
3. Submit the final product via `finish_work_order` after verifying all required outputs.  

## Retrieved Lessons
- **product-processing-workflow**: Sequential tool usage for core and joint preparation.  
- **sequential-product-validation-workflow**: Dependency chains ensure all required outputs are generated.  

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` with pre-supplied `formed_core` and `activated_joint`.  
2. **Package Unit**: Run `package_unit` on the assembled unit.  
3. **Submit**: Use `finish_work_order` to confirm the product meets acceptance criteria.  

## Cautions
- Avoid reprocessing pre-supplied outputs (e.g., `treated_core`, `form_core`).  
- Ensure `assemble_unit` and `package_unit` are executed in sequence.  
- Verify `finish_work_order` is called only after all required outputs are generated.  
- Monitor work units (24 available) and calls (32 remaining) to avoid overuse.  

Current observations and environment feedback always override this skill.