# Product-Orion Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified `product-orion` by verifying required outputs and completing missing steps with minimal resource use.  

## Possible Strategies  
Leverage pre-existing outputs (`form_core`, `assemble_unit`, etc.) and verify if additional steps like `tune_unit` or `package_unit` are required. Submit only when all acceptance-rule outputs are confirmed via inspection.  

## Retrieved Lessons  
- **dependency-w12-r05**: Confirms that `form_core`, `assemble_unit`, and `calibrate_bench` are prerequisites for product-orion, but starting_stock already includes these.  
- **dependency-w12-r19**: Highlights that `tune_unit` and `package_unit` are likely required for acceptance, as their omission caused a prior rejection.  
- **dependency-w12-r17**: Warns that `package_unit` may depend on unmet prerequisites (e.g., `tune_unit`).  

## Execution Checklist  
1. **Inspect** to confirm available outputs and remaining work units.  
   - Verify presence of `form_core`, `assemble_unit`, `calibrate_bench`, `treat_core`, `shaped joint`, and `activated joint` from starting_stock.  
   - Check if `tune_unit` and `package_unit` are missing.  

2. **Process missing outputs**:  
   - If `tune_unit` is absent, execute `tune_unit` (costs 1 work unit, 1 call).  
   - If `package_unit` is absent, execute `package_unit` (costs 1 work unit, 1 call).  

3. **Submit**:  
   - Use `finish_work_order` only after confirming all required outputs are present via `inspect`.  

## Cautions  
- Avoid reprocessing completed outputs (e.g., `form_core`) to prevent scrapping the workpiece.  
- If `inspect` reveals insufficient resources (work units < 2), prioritize steps requiring fewer calls.  
- If `package_unit` fails due to unmet dependencies, verify `tune_unit` and `calibrate_bench` are completed before retrying.  

Current observations and environment feedback always override this skill.