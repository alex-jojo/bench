# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for processing raw materials into finished products through core treatment, shaping, calibration, assembly, and packaging.

## Possible Strategies
Follow core preparation (treat_core), core formation (form_core), joint activation (activate_joint), joint shaping (shape_joint), bench calibration (calibrate_bench), unit assembly (assemble_unit), unit tuning (tune_unit), and final packaging (package_unit) to meet product-vela acceptance criteria.

## Retrieved Lessons
- **product-processing-workflow**: Sequential core-product flow with interdependent steps.
- **sequential-core-processing-workflow**: Interdependent step ordering for core and joint processing.
- **dependency-w09-r05**: Qualified product requirements for product-luma (form_core and assemble_unit suffice, but product-vela may require additional steps).

## Execution Checklist
1. **Treat Core**: Run `treat_core` to prepare the core for forming.  
   - Requires: No prerequisites (starting stock is empty).  
   - Output: `output:treat_core`.  

2. **Form Core**: Run `form_core` to shape the core into final form.  
   - Requires: `output:treat_core` (from step 1).  
   - Output: `output:form_core`.  

3. **Activate Joint**: Run `activate_joint` to produce the activated joint.  
   - Requires: No prerequisites (starting stock is empty).  
   - Output: `output:activate_joint`.  

4. **Shape Joint**: Run `shape_joint` to shape the activated joint.  
   - Requires: `output:activate_joint` (from step 3).  
   - Output: `output:shape_joint`.  

5. **Calibrate Bench**: Run `calibrate_bench` to ensure fixture calibration.  
   - Requires: No prerequisites (starting stock is empty).  
   - Output: `output:calibrate_bench`.  

6. **Assemble Unit**: Run `assemble_unit` to combine core and joint components.  
   - Requires: `output:form_core` (from step 2), `output:shape_joint` (from step 4), `output:activate_joint` (from step 3).  
   - Output: `output:assemble_unit`.  

7. **Tune Unit**: Run `tune_unit` to adjust the assembled unit.  
   - Requires: `output:assemble_unit` (from step 6).  
   - Output: `output:tune_unit`.  

8. **Package Unit**: Run `package_unit` to package the completed unit.  
   - Requires: `output:assemble_unit` (from step 6).  
   - Output: `output:package_unit`.  

9. **Submit Product**: Run `finish_work_order` to submit the product for acceptance.  
   - Requires: All outputs from steps 1–8.  
   - Output: Product-vela accepted.

## Cautions
- Missing any prerequisite output permanently scraps the workpiece.  
- Track work_units and remaining_calls to avoid over-consumption.  
- Ensure all steps are executed in the correct order to meet acceptance criteria.  
- If `calibrate_bench` is not required, skip it to save resources.  
- Verify that all outputs from acceptance rules are present before submission.  
- Do not skip steps like `tune_unit` or `package_unit` if they are required by the product-vela acceptance rules.