# Product Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver a qualified product by completing required processing steps after confirming the treated core is present in the initial stock.  

## Possible Strategies  
1. Inspect to confirm current outputs and identify missing processing steps.  
2. Execute missing operations in a logical sequence (form_core → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit).  
3. Verify all required outputs are present via inspection.  
4. Submit via `deliver` only when all acceptance rules are satisfied.  

## Retrieved Lessons  
- **form-core-output**: Indicates `form_core` is required before joint shaping or assembly.  
- **dependency-w06-r10**: Confirms that all seven outputs (form_core, treat_core, shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit) are required for delivery, but treat_core is already present.  
- **dependency-w06-r20**: Highlights that partial processing (e.g., treat_core alone) is insufficient for delivery acceptance.  

## Execution Checklist  
1. **Inspect** to verify `available_outputs` and confirm `output:treat_core` is present (starting_stock).  
2. If `output:form_core` is missing, execute `form_core` (consumes 1 work unit).  
3. Execute `shape_joint` (consumes 1 work unit).  
4. Execute `calibrate_bench` (consumes 1 work unit).  
5. Execute `assemble_unit` (consumes 1 work unit).  
6. Execute `tune_unit` (consumes 1 work unit).  
7. Execute `package_unit` (consumes 1 work unit).  
8. **Inspect** again to confirm all required outputs are present.  
9. Use `deliver` to submit the product (no work units consumed).  

## Cautions  
- Repeating any operation (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Ensure all seven outputs are present before delivery (treat_core is already present, but others must be generated).  
- Monitor work units (6 total required) and remaining calls (32 available).  
- If any step fails, inspect to diagnose missing prerequisites or resource constraints.  

Current observations and environment feedback always override this skill.