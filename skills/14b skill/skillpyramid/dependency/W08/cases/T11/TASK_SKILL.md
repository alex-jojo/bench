# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing and delivery of a qualified product requiring sequential processing steps and submission via the `deliver` tool.  

## Possible Strategies  
1. Confirm pre-existing outputs via `inspect`.  
2. Execute missing steps in dependency order: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`.  
3. Verify all required outputs are available.  
4. Submit using `deliver`.  

## Retrieved Lessons  
- **dependency-w08-r09**: Conditional processing requires executing six steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) in sequence if any are missing.  
- **dependency-w08-r20**: Avoid redundant processing if required outputs are already present.  
- **dependency-w08-r10**: `calibrate_bench` is a prerequisite for `tune_unit` and `package_unit`.  

## Execution Checklist  
1. **Inspect** to confirm `output:form_core` and `output:treat_core` are present in starting stock (no action needed if already confirmed).  
2. **Execute `shape_joint`** to produce `output:shape_joint` (required for `assemble_unit`).  
3. **Execute `assemble_unit`** to produce `output:assemble_unit` (required for `calibrate_bench`).  
4. **Execute `calibrate_bench`** to produce `output:calibrate_bench` (prerequisite for `tune_unit` and `package_unit`).  
5. **Execute `tune_unit`** to produce `output:tune_unit` (required for `package_unit`).  
6. **Execute `package_unit`** to produce `output:package_unit` (final step before delivery).  
7. **Inspect** again to confirm all outputs are available.  
8. **Call `deliver`** to submit the product.  

## Cautions  
- Repeating completed operations (e.g., `calibrate_bench`) will permanently scrap the workpiece.  
- Ensure `calibrate_bench` is completed before `tune_unit` and `package_unit`.  
- Verify work units are sufficient for all steps (24 units available, 5 steps required).  
- Do not skip steps like `shape_joint` or `assemble_unit` even if not explicitly mentioned in starting stock.  

Current observations and environment feedback always override this skill.