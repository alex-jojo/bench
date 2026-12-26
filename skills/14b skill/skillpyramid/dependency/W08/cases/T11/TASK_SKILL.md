# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery workflow for producing and delivering a qualified product using pre-processed core outputs.  

## Possible Strategies  
1. Verify pre-processed core outputs (`treat_core`, `form_core`) are available from starting stock.  
2. Sequentially execute `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` to complete required outputs.  
3. Submit via `deliver` only after all acceptance rules are satisfied.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Confirmed sequential dependencies for assembly and calibration steps.  
- **dependency-w08-r07**: Validated that `treat_core` and `form_core` are pre-present and reusable.  
- **dependency-w08-r02**: Ensured `form_core` is not reprocessed if already in starting stock.  

## Execution Checklist  
1. **Inspect** to confirm `treat_core` and `form_core` are available in `available_outputs`.  
2. Execute `shape_joint` (requires no inputs, produces `output:shape_joint`).  
3. Execute `assemble_unit` (requires `output:shape_joint` and `form_core`, produces `output:assemble_unit`).  
4. Execute `calibrate_bench` (requires `output:assemble_unit`, produces `output:calibrate_bench`).  
5. Execute `tune_unit` (requires `output:calibrate_bench`, produces `output:tune_unit`).  
6. Execute `package_unit` (requires `output:tune_unit`, produces `output:package_unit`).  
7. **Inspect** again to confirm all required outputs (`treat_core`, `form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  
8. Submit via `deliver` tool to complete the work order.  

## Cautions  
- Avoid reprocessing `treat_core` or `form_core` (already in starting stock).  
- Ensure sufficient work units (24 available, 5 steps required).  
- Validate all delivery prerequisites via `inspect` before submission to prevent irreversible errors.  

Current observations and environment feedback always override this skill.