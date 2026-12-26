# Product Delivery with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly-and-delivery: Ensure all required processing steps are completed in sequence with prerequisite validation, then submit the final product for delivery.  

## Possible Strategies  
1. Use prerequisite validation before each tool execution to avoid scrapping the workpiece.  
2. Follow the observed sequence: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `deliver`, as derived from `dependency-w02-r05` and `process-with-prerequisite-validation`.  
3. Confirm all required outputs are present via inspection before submission.  

## Retrieved Lessons  
- **process-with-prerequisite-validation**: Always validate required inputs (e.g., `treat_core` for `form_core`) before executing a tool.  
- **dependency-w02-r05**: Ensure all processing steps (even redundant ones like `form_core` after `treat_core`) are completed before submission.  
- **validate-prerequisites**: Prevent irreversible failure by checking inputs (e.g., confirming `output:activate_joint` is absent before executing `shape_joint`).  

## Execution Checklist  
1. **Inspect** available_outputs to confirm `output:treat_core` is present (from starting_stock) and no conflicting outputs exist.  
2. **Validate prerequisites** for `form_core` (requires `treat_core`).  
3. Execute `form_core` (consumes 1 work unit, 1 call).  
4. **Validate prerequisites** for `activate_joint` (no inputs required).  
5. Execute `activate_joint` (consumes 1 work unit, 1 call).  
6. **Validate prerequisites** for `shape_joint` (requires `output:activate_joint`).  
7. Execute `shape_joint` (consumes 1 work unit, 1 call).  
8. **Validate prerequisites** for `calibrate_bench` (no inputs required).  
9. Execute `calibrate_bench` (consumes 1 work unit, 1 call).  
10. **Validate prerequisites** for `assemble_unit` (requires `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`).  
11. Execute `assemble_unit` (consumes 1 work unit, 1 call).  
12. **Inspect** to confirm all required outputs are present (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`).  
13. Use `deliver` to submit the product (consumes 1 call, no work unit).  

## Cautions  
- Repeating a completed operation (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Work units are limited (24 available); ensure no redundant steps are executed.  
- Delivery can only occur after all required outputs are present in `available_outputs`.  

Current observations and environment feedback always override this skill.