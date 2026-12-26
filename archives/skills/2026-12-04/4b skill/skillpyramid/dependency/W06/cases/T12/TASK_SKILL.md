# Assemble and Package Vela Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package the product-vela using the activated joint and treated core from starting stock, followed by required processing steps.

## Possible Strategies
1. Use the existing treated core and activated joint as inputs for core processing.
2. Follow the sequential workflow: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → finish_work_order.
3. Verify all required outputs are present before submission.

## Retrieved Lessons
- **sequential-core-processing-workflow**: Requires core treatment (treat_core), core forming (form_core), joint shaping (shape_joint), assembly (assemble_unit), calibration (calibrate_bench), tuning (tune_unit), and packaging (package_unit).
- **dependency-w06-r04**: Directly apply shape_joint when activated joint is available.
- **dependency-w06-r08**: Calibrate_bench and tune_unit are required steps for qualification.

## Execution Checklist
1. **form_core**: Run the core-forming station using the treated core from starting stock.  
   - Requires: `output:treat_core` (available in starting stock).  
   - Produces: `output:form_core`.  

2. **shape_joint**: Run the joint-shaping station using the activated joint from starting stock.  
   - Requires: `output:activate_joint` (available in starting stock).  
   - Produces: `output:shape_joint`.  

3. **assemble_unit**: Assemble the unit using `output:form_core`, `output:shape_joint`, and `output:activate_joint`.  
   - Requires: `output:form_core`, `output:shape_joint`, `output:activate_joint`.  
   - Produces: `output:assemble_unit`.  

4. **calibrate_bench**: Run fixture calibration to produce calibrated fixture output.  
   - Requires: No prerequisites (calibration is mandatory per dependency-w06-r08).  
   - Produces: `output:calibrate_bench`.  

5. **tune_unit**: Run the tuning station to produce tuning-station output.  
   - Requires: No prerequisites (tuning is mandatory per dependency-w06-r08).  
   - Produces: `output:tune_unit`.  

6. **package_unit**: Run the packaging station to produce packaging-station output.  
   - Requires: `output:assemble_unit` (from step 3).  
   - Produces: `output:package_unit`.  

7. **finish_work_order**: Submit the assembled product for acceptance.  
   - Requires: All outputs (`output:assemble_unit`, `output:package_unit`, and others from steps 4–6).  
   - Submits: `product-vela` as the final output.  

## Cautions
- **Resource Management**: Ensure work units (24) are sufficient for all steps (7 steps = 7 work units).  
- **Sequential Dependency**: Skipping steps (e.g., skipping calibrate_bench) may invalidate qualification.  
- **No Repeats**: Reusing completed outputs (e.g., `output:assemble_unit`) scraps the workpiece.  
- **Final Inspection**: Confirm all required outputs are present in `available_outputs` before submission.  

Current observations and environment feedback always override this skill.