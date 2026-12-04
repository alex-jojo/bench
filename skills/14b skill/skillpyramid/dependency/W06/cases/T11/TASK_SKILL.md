# Product Delivery Assembly Protocol  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver a qualified product by completing required assembly, calibration, tuning, and packaging steps, leveraging pre-existing core treatment and formation outputs.  

## Possible Strategies  
1. Confirm availability of pre-existing `treat_core` and `form_core` outputs from starting_stock.  
2. Execute missing steps in logical sequence: `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`.  
3. Verify all delivery prerequisites via `inspect` before submission.  
4. Submit via `deliver` tool once all required outputs are present.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Confirms the necessity of sequential processing for joint shaping, calibration, assembly, tuning, and packaging.  
- **dependency-w06-r10**: Validates that delivery requires all seven outputs (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) when starting_stock lacks completeness.  
- **dependency-w06-r01**: Confirms `treat_core` and `form_core` are already present, avoiding redundant core processing.  

## Execution Checklist  
1. **Inspect** available_outputs to confirm `treat_core` and `form_core` are present.  
2. **Execute** `shape_joint` (requires no inputs, produces `output:shape_joint`).  
3. **Execute** `calibrate_bench` (produces `output:calibrate_bench`).  
4. **Execute** `assemble_unit` (requires all prior outputs, produces `output:assemble_unit`).  
5. **Execute** `tune_unit` (produces `output:tune_unit`).  
6. **Execute** `package_unit` (produces `output:package_unit`).  
7. **Inspect** again to confirm all seven required outputs are in `available_outputs`.  
8. **Submit** via `deliver` tool to complete the work order.  

## Cautions  
- Do not repeat `treat_core` or `form_core` as they are already present in starting_stock.  
- Ensure `calibrate_bench` precedes `assemble_unit` to avoid invalid assembly states.  
- Monitor work_units to prevent exhaustion during processing (24 units available; 6 steps × 1 unit each = 6 units used).  
- If `inspect` reveals missing outputs, backtrack and complete prerequisites before resubmitting.  

Current observations and environment feedback always override this skill.