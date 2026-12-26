# Product Delivery Validation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential processing of pre-existing components to assemble, tune, and package a product for delivery, ensuring all required outputs are generated and submitted for acceptance.

## Possible Strategies
1. Use pre-existing starting stock components (treated core, shaped joint, formed core, activated joint) to assemble the unit.
2. Tune the assembled unit.
3. Package the tuned unit.
4. Submit the packaged unit for delivery.

## Retrieved Lessons
- **product-acceptance-processing-pipeline**: Requires ordered processing of `assemble_unit` and `package_unit` for product validation.
- **sequential-tool-based-product-validation-framework**: Emphasizes step-by-step processing to meet acceptance criteria.
- **dependency-w02-r07**: Confirms that `assemble_unit`, `tune_unit`, and `package_unit` are critical for qualified product production.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to combine the formed core and activated joint into a unit.  
   - Required inputs: `formed_core` (starting stock), `activated_joint` (starting stock).  
   - Output: `assemble_unit`.  

2. **Tune Unit**: Run `tune_unit` to finalize the assembled unit.  
   - Required input: `assemble_unit` (from Step 1).  
   - Output: `tune_unit`.  

3. **Package Unit**: Run `package_unit` to prepare the tuned unit for delivery.  
   - Required input: `tune_unit` (from Step 2).  
   - Output: `package_unit`.  

4. **Submit for Delivery**: Use `deliver` to submit the packaged unit for acceptance.  
   - Ensure all required outputs (`assemble_unit`, `package_unit`) are present in `available_outputs`.  

## Cautions
- Avoid redundant operations (e.g., reusing `activate_joint` or `shape_joint` as they are already in starting stock).  
- Check `available_outputs` after each step to confirm completion and resource efficiency.  
- If `package_unit` fails, reinspect prior steps to ensure all prerequisites are met.  
- Resource constraints (24 work units) limit the number of steps; prioritize critical outputs.  

Current observations and environment feedback always override this skill.