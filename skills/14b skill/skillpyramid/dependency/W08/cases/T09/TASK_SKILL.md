# Product Assembly and Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-product-delivery: Produce and deliver one qualified product by sequentially processing raw stock through core formation, joint shaping, assembly, tuning, packaging, and delivery while managing work units and operation dependencies.  

## Possible Strategies  
1. **Core Preparation**: Form and treat core components (`form_core` → `treat_core`) as foundational prerequisites.  
2. **Joint Processing**: Shape and activate joints (`shape_joint` → `activate_joint`) to enable structural assembly.  
3. **Structural Assembly**: Assemble units (`assemble_unit`) after core and joint preparation.  
4. **Fixture Calibration**: Calibrate fixtures (`calibrate_bench`) *after* assembly (dependency confirmed by `dependency-w08-r15`).  
5. **Final Tuning**: Tune assembled units (`tune_unit`) post-calibration.  
6. **Packaging**: Package the tuned product (`package_unit`) as a delivery prerequisite.  
7. **Delivery**: Submit via `deliver` tool only after all required outputs are available and acceptance rules are satisfied (per `dependency-w08-r09`).  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Sequential processing with interdependent steps (e.g., `calibrate_bench` requires `assemble_unit`).  
- **dependency-w08-r20**: Verify initial stock (`starting_stock` is empty, so all steps must be executed).  
- **dependency-w08-r09**: `deliver` must be invoked after all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are confirmed via inspection.  
- **dependency-w08-r15**: `calibrate_bench` requires `assemble_unit` as a prerequisite.  

## Execution Checklist  
1. **Inspect** initial state to confirm `starting_stock` has no prior outputs.  
2. **Form core** (`form_core`) using 1 work unit.  
3. **Treat core** (`treat_core`) using 1 work unit.  
4. **Shape joint** (`shape_joint`) using 1 work unit.  
5. **Activate joint** (`activate_joint`) using 1 work unit.  
6. **Assemble unit** (`assemble_unit`) using 1 work unit.  
7. **Calibrate bench** (`calibrate_bench`) using 1 work unit (requires `assemble_unit` from step 6).  
8. **Tune unit** (`tune_unit`) using 1 work unit.  
9. **Package unit** (`package_unit`) using 1 work unit.  
10. **Inspect** to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  
11. **Deliver** via `deliver` tool to complete the work order.  

## Cautions  
- **Avoid reprocessing**: Repeating completed operations (e.g., `form_core` after it’s already done) will scrap the workpiece (per `dependency-w08-r20`).  
- **Verify dependencies**: `calibrate_bench` requires `assemble_unit` (per `dependency-w08-r15`).  
- **Resource constraints**: Ensure sufficient work units (24 available initially; 8 steps × 1 unit each = 16 units used, leaving 8).  
- **Submission protocol**: Use `deliver` only after all acceptance rules are met (per `dependency-w08-r09`).  

Current observations and environment feedback always override this skill.