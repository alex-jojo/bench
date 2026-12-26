# Product-Luma Assembly Sequence with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product Assembly with Prerequisite Validation for qualified `product-luma`  

## Possible Strategies  
Execute core formation, joint activation, shaping, calibration, assembly, and submission in sequence while validating prerequisites at each step to avoid irreversible workpiece failure.  

## Retrieved Lessons  
- **validate-prerequisites**: Execute tools only after confirming required inputs are available (e.g., `form_core` requires no inputs but must precede `activate_joint`).  
- **dependency-w02-r05**: Follow sequential processing for product-luma assembly (`form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`).  
- **process-with-prerequisite-validation**: Prevent irreversible failure by checking prerequisites before each operation.  

## Execution Checklist  
1. **Validate core formation prerequisites**  
   - Use `inspect` to confirm `available_outputs` contains no conflicting outputs.  
   - Ensure `work_units` ≥ 1.  
   - Execute `form_core` to produce `output:form_core`.  

2. **Validate joint activation prerequisites**  
   - Use `inspect` to confirm `output:form_core` is present.  
   - Ensure `work_units` ≥ 1.  
   - Execute `activate_joint` to produce `output:activate_joint`.  

3. **Validate joint shaping prerequisites**  
   - Use `inspect` to confirm `output:activate_joint` is present.  
   - Ensure `work_units` ≥ 1.  
   - Execute `shape_joint` to produce `output:shape_joint`.  

4. **Validate calibration prerequisites**  
   - Use `inspect` to confirm `output:shape_joint` is present.  
   - Ensure `work_units` ≥ 1.  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`.  

5. **Validate assembly prerequisites**  
   - Use `inspect` to confirm all prior outputs (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`) are present.  
   - Ensure `work_units` ≥ 1.  
   - Execute `assemble_unit` to produce `output:assemble_unit`.  

6. **Submit completed product**  
   - Use `inspect` to confirm `output:assemble_unit` is present.  
   - Execute `finish_work_order` to submit `product-luma`.  

## Cautions  
- Never repeat a processing step after it has been attempted (e.g., re-running `form_core` after step 1 will scrap the workpiece).  
- Ensure `work_units` are sufficient before executing operations (minimum 1 per step).  
- Use `inspect` to verify `available_outputs` before proceeding to subsequent steps.  
- Avoid assuming prior processing steps if `starting_stock` is empty (e.g., `treat_core` may be pre-existing but `form_core` is explicitly required).  

Current observations and environment feedback always override this skill.