# Product Assembly and Delivery Strategy  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product assembly and delivery workflow when starting with a pre-treated core output, ensuring all delivery prerequisites are met with minimal resource expenditure.  

## Possible Strategies  
Leverage the existing `output:treat_core` from starting_stock, sequence assembly/tuning/package operations in optimal order, and finalize with delivery submission. Follow the validated sequence from dependency-w05-r10 while skipping redundant steps.  

## Retrieved Lessons  
- **dependency-w05-r10** confirms the validated sequence: `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver` for product delivery.  
- **product-assembly-delivery-workflow** defines the structure of sequential prerequisite dependencies for manufacturing.  
- **dependency-w05-r01** confirms that `treat_core` is already present and does not require reprocessing.  

## Execution Checklist  
1. **Confirm starting_stock**: Verify `output:treat_core` is present (already confirmed in initial observation).  
2. **Execute `form_core`**: Produces `output:form_core` (required for product assembly).  
3. **Execute `shape_joint`**: Produces `output:shape_joint` (prerequisite for calibration).  
4. **Execute `calibrate_bench`**: Produces `output:calibrate_bench` (required for assembly).  
5. **Execute `assemble_unit`**: Produces `output:assemble_unit` (core assembly step).  
6. **Execute `tune_unit`**: Produces `output:tune_unit` (final tuning step).  
7. **Execute `package_unit`**: Produces `output:package_unit` (final packaging step).  
8. **Inspect available_outputs**: Confirm all required outputs (`form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  
9. **Submit via `deliver`**: Use the delivery tool to finalize the work order.  

## Cautions  
- Avoid reprocessing `treat_core` (already present in starting_stock) to prevent scrapping the workpiece.  
- Ensure sufficient work_units remain for all steps (24 available, 7 steps required = 7 work_units consumed).  
- Delivery requires all product acceptance rules to be satisfied (inspect before submitting).  
- Do not reorder steps unless dependencies are explicitly confirmed as flexible (e.g., `calibrate_bench` before `assemble_unit`).  

Current observations and environment feedback always override this skill.