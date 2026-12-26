# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-product-delivery: Produce a qualified product by sequentially executing core formation, joint shaping, assembly, and packaging operations, then submitting for delivery acceptance.  

## Possible Strategies  
1. **Validate starting stock** via inspection to confirm no prior processing exists (as per `starting_stock`).  
2. **Sequence core formation and treatment** (`form_core` → `treat_core`) as foundational steps, as demonstrated in *dependency-w11-r01*.  
3. **Shape and activate joints** (`shape_joint` → `activate_joint`) to satisfy assembly prerequisites.  
4. **Assemble, tune, and package** (`assemble_unit` → `tune_unit` → `package_unit`) to finalize the product.  
5. **Submit via `deliver`** only after all required outputs are validated, leveraging *workflow-composition-for-output-production*’s emphasis on prerequisite validation.  

## Retrieved Lessons  
- *workflow-composition-for-output-production* establishes that processing steps must be executed in an order satisfying dependencies (e.g., `form_core` before `assemble_unit`).  
- *dependency-w11-r10* confirms a validated sequence: `treat_core` → `shape_joint` → `calibrate_bench` → `tune_unit` → `form_core` → `assemble_unit` → `package_unit` → `deliver`.  
- *dependency-w11-r20* emphasizes inspecting preloaded outputs and avoiding redundant processing (e.g., skipping `form_core` if `output:form_core` were preloaded).  

## Execution Checklist  
1. **Inspect** to confirm `starting_stock` contains no prior outputs (as observed).  
2. **Execute `form_core`** to produce `output:form_core` (consumes 1 work unit).  
3. **Execute `treat_core`** to produce `output:treat_core` (consumes 1 work unit).  
4. **Execute `shape_joint`** to produce `output:shape_joint` (consumes 1 work unit).  
5. **Execute `activate_joint`** to produce `output:activate_joint` (consumes 1 work unit).  
6. **Execute `calibrate_bench`** to produce `output:calibrate_bench` (consumes 1 work unit).  
7. **Execute `assemble_unit`** to produce `output:assemble_unit` (consumes 1 work unit).  
8. **Execute `tune_unit`** to produce `output:tune_unit` (consumes 1 work unit).  
9. **Execute `package_unit`** to produce `output:package_unit` (consumes 1 work unit).  
10. **Inspect** to confirm all required outputs (`output:form_core`, `output:treat_core`, `output:shape_joint`, `output:activate_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`) are present.  
11. **Submit via `deliver`** to finalize delivery (costs 0 work units).  

## Cautions  
- Repeating any processing step (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Ensure all prerequisites are met before executing dependent operations (e.g., `assemble_unit` requires `output:form_core` and `output:treat_core`).  
- Monitor work units (24 available) and remaining calls (32) to avoid exhausting resources mid-process.  
- If `output:treat_core` or `output:form_core` were preloaded in `starting_stock`, skip their reprocessing to save resources (per *dependency-w11-r20*).  

Current observations and environment feedback always override this skill.