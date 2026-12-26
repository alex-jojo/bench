# Product-Nova Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified product-nova by leveraging pre-treated components (treated core, activated joint, formed core) and completing final assembly and packaging steps.  

## Possible Strategies  
1. Reuse pre-existing components from starting_stock (treated core, activated joint, formed core).  
2. Execute `assemble_unit` to generate `output:assemble_unit`.  
3. Execute `package_unit` to generate `output:package_unit`.  
4. Submit via `finish_work_order` when all required outputs are available.  

## Retrieved Lessons  
- **dependency-w01-r09**: Confirms that `assemble_unit` and `package_unit` are critical for product-nova, with `finish_work_order` as the submission tool.  
- **dependency-w01-r07**: Validates that pre-existing `form_core`, `treat_core`, and `calibrate_bench` (if present) are prerequisites, which align with the current starting_stock.  
- **dependency-w01-r08**: Highlights that `package_unit` must be executed before submission, and repeated operations will scrap the workpiece.  

## Execution Checklist  
1. **Inspect** available_outputs to confirm starting_stock contains:  
   - `output:treat_core`  
   - `output:activate_joint`  
   - `output:form_core`  
2. **Run `assemble_unit`** (costs 1 work unit) to produce `output:assemble_unit`.  
3. **Run `package_unit`** (costs 1 work unit) to produce `output:package_unit`.  
4. **Verify** all required outputs are present:  
   - `output:assemble_unit`  
   - `output:package_unit`  
   - Pre-existing `output:treat_core`, `output:activate_joint`, `output:form_core`  
5. **Submit** using `finish_work_order` when all outputs are confirmed.  

## Cautions  
- Repeating `assemble_unit` or `package_unit` will permanently scrap the workpiece.  
- Ensure sufficient work_units (minimum 2 remaining) before executing final steps.  
- Do not omit `package_unit`—it is required for product-nova acceptance.  
- If `inspect` reveals missing prerequisites, abort and report.  

Current observations and environment feedback always override this skill.