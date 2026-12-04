# Product-Vela Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified product-vela by completing required processing steps after leveraging pre-existing activated joint and treated core outputs.  

## Possible Strategies  
1. Confirm availability of pre-existing `output:activate_joint` and `output:treat_core` from starting_stock.  
2. Execute minimal required processing steps (`shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) in logical sequence.  
3. Submit via `finish_work_order` once all acceptance criteria are met.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Validated that `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` are critical for product-vela acceptance.  
- **dependency-w06-r19**: Confirmed that redundant steps (e.g., `form_core` when `treat_core` is present) must be avoided to preserve work units.  
- **dependency-w06-r06**: Established that `shape_joint` and `calibrate_bench` are mandatory for product-vela, even with pre-existing `output:activate_joint`.  

## Execution Checklist  
1. **Verify Starting Stock**:  
   - Confirm `output:activate_joint` and `output:treat_core` are present (no action required).  
2. **Shape Joint**:  
   - Run `shape_joint` (requires `output:activate_joint`).  
3. **Calibrate Fixture**:  
   - Run `calibrate_bench` (independent, no prerequisites).  
4. **Assemble Unit**:  
   - Run `assemble_unit` (requires `output:treat_core` and `output:shape_joint`).  
5. **Tune Assembled Unit**:  
   - Run `tune_unit` (requires `assemble_unit` output).  
6. **Package Final Product**:  
   - Run `package_unit` (requires `tune_unit` output).  
7. **Submit Product**:  
   - Use `finish_work_order` (requires all outputs: `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`).  

## Cautions  
- Do not reprocess `output:activate_joint` or `output:treat_core` (already present in starting_stock).  
- Ensure `calibrate_bench` is completed before `assemble_unit` to avoid invalid assembly.  
- Verify work unit sufficiency (24 available) before executing steps; each operation consumes 1 work unit.  
- If `finish_work_order` fails, inspect `available_outputs` to identify missing prerequisites.  

Current observations and environment feedback always override this skill.