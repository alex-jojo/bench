# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-workflow to produce and deliver a qualified product while managing work units and calls.  

## Possible Strategies  
Sequence core formation, joint shaping, assembly, packaging, and delivery while validating output dependencies and managing resource consumption.  

## Retrieved Lessons  
- **dependency-w12-r05** (Core-Assembly Sequence for Product-orion): Confirmed that `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order` satisfies product-orion targets.  
- **dependency-w12-r10** (Product Delivery Sequence): Identified that `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit` → `deliver` meets delivery requirements.  
- **prerequisite-dependency-management**: Enforced strict validation of prerequisites (e.g., `form_core` before `assemble_unit`) and inspection of intermediate outputs.  

## Execution Checklist  
1. **Validate Starting Stock**: Confirm no prior processing outputs exist (`starting_stock` is empty).  
2. **Form Core**: Execute `form_core` to generate `output:form_core` (1 work unit, 1 call).  
3. **Treat Core**: Execute `treat_core` to generate `output:treat_core` (1 work unit, 1 call).  
4. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint` (1 work unit, 1 call).  
5. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (1 work unit, 1 call).  
6. **Calibrate Bench**: Execute `calibrate_bench` to generate `output:calibrate_bench` (1 work unit, 1 call).  
7. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit` (1 work unit, 1 call).  
8. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit` (1 work unit, 1 call).  
9. **Package Unit**: Execute `package_unit` to generate `output:package_unit` (1 work unit, 1 call).  
10. **Inspect Outputs**: Use `inspect` to confirm all required outputs are present in `available_outputs`.  
11. **Deliver Product**: Submit via `deliver` tool to finalize delivery (0 work units, 1 call).  

## Cautions  
- **Avoid Redundant Processing**: Repeating steps (e.g., re-running `form_core`) scrapps the workpiece.  
- **Validate Prerequisites**: Ensure `form_core` is complete before `assemble_unit`, `shape_joint` before `activate_joint`, etc.  
- **Monitor Resources**: With 24 work units and 32 calls available, execute steps sequentially to avoid exceeding limits.  
- **Submission Timing**: Submit only when all required outputs (e.g., `output:package_unit`) are confirmed via `inspect`.  

Current observations and environment feedback always override this skill.