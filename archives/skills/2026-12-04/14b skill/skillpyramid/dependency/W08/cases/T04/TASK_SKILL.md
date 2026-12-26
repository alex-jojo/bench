# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Execute a product delivery workflow when the starting stock includes `output:activate_joint` but requires sequential processing of core, unit, and packaging steps.  

## Possible Strategies  
1. Verify the presence of `output:activate_joint` in the starting stock.  
2. Execute missing core processing (`form_core` → `treat_core`).  
3. Execute unit assembly (`assemble_unit` → `tune_unit`).  
4. Execute packaging (`package_unit`).  
5. Submit via `deliver` after all required outputs are confirmed.  

## Retrieved Lessons  
- **dependency-w08-r09**: Conditional processing based on `starting_stock` status; ensures all six critical steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are completed in valid order.  
- **dependency-w08-r20**: Direct submission via `finish_work_order` or `deliver` when required outputs are complete, avoiding redundant processing.  
- **dependency-w08-r17**: Packaging (`package_unit`) requires prior completion of `tune_unit`, which itself depends on `calibrate_bench`.  

## Execution Checklist  
1. **Verify Starting Stock**:  
   - Use `inspect` to confirm `output:activate_joint` is present (as per `starting_stock`).  
   - Confirm no prior outputs for `form_core`, `treat_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, or `package_unit`.  

2. **Process Core Components**:  
   - Run `form_core` to produce `output:form_core`.  
   - Run `treat_core` to produce `output:treat_core`.  

3. **Shape and Assemble Unit**:  
   - Run `shape_joint` to produce `output:shape_joint`.  
   - Run `assemble_unit` to produce `output:assemble_unit`.  

4. **Calibrate and Tune**:  
   - Run `calibrate_bench` to produce `output:calibrate_bench` (prerequisite for `tune_unit`).  
   - Run `tune_unit` to produce `output:tune_unit`.  

5. **Package the Product**:  
   - Run `package_unit` to produce `output:package_unit` (requires `output:tune_unit` as per dependency-w08-r17).  

6. **Final Verification and Submission**:  
   - Use `inspect` to confirm all outputs (`form_core`, `treat_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are in `available_outputs`.  
   - Submit via `deliver` to complete the work order.  

## Cautions  
- **Avoid Redundant Processing**: Repeating completed operations (e.g., `form_core`, `calibrate_bench`) will irreversibly scrap the workpiece.  
- **Sequential Dependencies**:  
  - `calibrate_bench` must precede `tune_unit` and `package_unit`.  
  - `tune_unit` must precede `package_unit`.  
- **Work Units**: Ensure sufficient `work_units` (24 available) to complete all steps.  
- **Direct Submission**: Do not call `deliver` prematurely; all six critical outputs must be confirmed via `inspect` first.  

Current observations and environment feedback always override this skill.