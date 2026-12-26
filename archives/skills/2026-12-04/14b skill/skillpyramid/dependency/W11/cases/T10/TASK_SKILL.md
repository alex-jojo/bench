# Product Delivery Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Complete product delivery with minimal calls/work units when partial processing (e.g., treated core) is already present in starting stock.  

## Possible Strategies  
1. Validate prerequisites for each step using `validate-processing-prerequisites`.  
2. Execute missing processing steps in optimal order (form_core → shape_joint → activate_joint → assemble_unit → package_unit).  
3. Confirm all delivery requirements are met via inspection before submitting.  

## Retrieved Lessons  
- **dependency-w11-r20**: Direct submission is invalid unless all delivery requirements are explicitly met.  
- **validate-processing-prerequisites**: Always validate inputs before executing steps to avoid scrapping the workpiece.  
- **dependency-w11-r18**: Product delivery requires all explicitly listed outputs (e.g., `package_unit`, `tune_unit`).  

## Execution Checklist  
1. **Inspect** to confirm `available_outputs` (starting_stock has `output:treat_core`).  
2. Validate prerequisites for `form_core` (requires `output:treat_core`).  
3. Execute `form_core` (uses 1 work unit).  
4. Validate prerequisites for `shape_joint` (requires `output:form_core`).  
5. Execute `shape_joint` (uses 1 work unit).  
6. Validate prerequisites for `activate_joint` (requires `output:shape_joint`).  
7. Execute `activate_joint` (uses 1 work unit).  
8. Validate prerequisites for `assemble_unit` (requires `output:activate_joint` and `output:form_core`).  
9. Execute `assemble_unit` (uses 1 work unit).  
10. Validate prerequisites for `package_unit` (requires `output:assemble_unit`).  
11. Execute `package_unit` (uses 1 work unit).  
12. **Inspect** again to confirm all required outputs (`output:package_unit`, `output:treat_core`, etc.) are present.  
13. Submit via `deliver` (no work unit cost).  

## Cautions  
- Repeating completed operations (e.g., `form_core` after `output:form_core` exists) will irreversibly scrap the workpiece.  
- Ensure `work_units` ≥ remaining steps (currently 24 units available; 5 steps required).  
- If `inspect` reveals missing dependencies (e.g., `output:tune_unit`), adjust the sequence accordingly.  

Current observations and environment feedback always override this skill.