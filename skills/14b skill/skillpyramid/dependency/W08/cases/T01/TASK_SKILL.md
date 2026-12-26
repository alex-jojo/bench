# Product-Nova Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified product-nova by completing required processing steps in sequence, leveraging pre-existing activated joint and treated core outputs.  

## Possible Strategies  
1. Reuse pre-existing `output:activate_joint` and `output:treat_core` from starting_stock.  
2. Execute missing steps in the sequence: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit`.  
3. Confirm all required outputs are present via inspection before submission.  
4. Submit via `finish_work_order` once all acceptance criteria are met.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Sequential processing requires dependencies (e.g., `shape_joint` must precede `assemble_unit`).  
- **dependency-w08-r07**: Pre-existing outputs avoid redundant processing (e.g., no need to reprocess `activate_joint`).  
- **dependency-w08-r18**: Missing outputs (e.g., `tune_unit`) may cause submission failure; ensure all required steps are completed.  

## Execution Checklist  
1. **Inspect** to confirm `output:activate_joint` and `output:treat_core` are present in starting_stock.  
2. Execute `shape_joint` (requires no prerequisites, produces `output:shape_joint`).  
3. Execute `assemble_unit` (requires `output:shape_joint`, produces `output:assemble_unit`).  
4. Execute `calibrate_bench` (requires `output:assemble_unit`, produces `output:calibrate_bench`).  
5. Execute `tune_unit` (requires `output:calibrate_bench`, produces `output:tune_unit`).  
6. **Inspect** again to verify all required outputs (`output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`) are present.  
7. Submit via `finish_work_order` to confirm product-nova acceptance.  

## Cautions  
- Repeating completed operations (e.g., `shape_joint` again) will permanently scrap the workpiece.  
- Ensure sufficient work_units (minimum 4 required for the 4 steps).  
- If `finish_work_order` fails, verify all required outputs are present and no steps were skipped.  
- Avoid assuming `package_unit` is required unless explicitly stated in acceptance rules.  

Current observations and environment feedback always override this skill.