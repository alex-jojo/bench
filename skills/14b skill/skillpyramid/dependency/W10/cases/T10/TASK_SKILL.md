# Product Delivery Sequence Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery-sequence: Deliver a qualified product by completing required assembly, calibration, and packaging steps after confirming the treated core is available.  

## Possible Strategies  
1. **Inspect** to confirm the treated core is present in starting_stock.  
2. **Execute missing processing steps** in sequence: form_core → activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit.  
3. **Verify** all delivery prerequisites (outputs) are satisfied.  
4. **Submit** via the `deliver` tool when all required outputs are present.  

## Retrieved Lessons  
- **dependency-w10-r06**: Core and joint processing must follow a strict sequence (shape_joint → assemble_unit), and calibrate_bench is required before submission.  
- **dependency-w10-r19**: form_core and activate_joint are prerequisites for product-vela assembly, even if not explicitly stated in starting_stock.  
- **manufacturing-workflow-sequential-processing**: Processing steps must be executed in order with dependencies, and reusing completed operations scrapps the workpiece.  

## Execution Checklist  
1. **Inspect** to confirm `output:treat_core` is available (already present per starting_stock).  
2. **Check for `output:form_core`**: If missing, run `form_core` (costs 1 work unit).  
3. **Check for `output:activate_joint`**: If missing, run `activate_joint` (costs 1 work unit).  
4. **Run `shape_joint`** (costs 1 work unit) to produce `output:shape_joint` (required prerequisite for `assemble_unit`).  
5. **Run `assemble_unit`** (costs 1 work unit) to produce `output:assemble_unit`.  
6. **Run `calibrate_bench`** (costs 1 work unit) to produce `output:calibrate_bench` (required before submission).  
7. **Run `tune_unit`** (costs 1 work unit) to produce `output:tune_unit`.  
8. **Run `package_unit`** (costs 1 work unit) to produce `output:package_unit`.  
9. **Inspect** again to confirm all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, `treat_core`) are present.  
10. **Submit** via `deliver` tool (costs 0 work units) when all outputs are validated.  

## Cautions  
- **Avoid repeating operations**: Reusing completed steps (e.g., `form_core`) will scrap the workpiece.  
- **Work unit limits**: Ensure steps are executed efficiently (24 units available; 7 steps required).  
- **Delivery prerequisites**: All outputs must be present in `available_outputs` before calling `deliver`.  
- **Order dependencies**: `shape_joint` must precede `assemble_unit`; `calibrate_bench` must precede `tune_unit`.  

Current observations and environment feedback always override this skill.