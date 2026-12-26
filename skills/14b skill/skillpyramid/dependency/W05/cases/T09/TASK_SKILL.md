# Product Core Assembly and Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery requiring sequential processing of core formation, treatment, joint shaping, calibration, assembly, tuning, packaging, and final submission.  

## Possible Strategies  
Execute processing steps in a predefined sequence to ensure all required outputs are generated before submission. Reuse outputs where applicable, but avoid repeating operations (which would scrap the workpiece).  

## Retrieved Lessons  
- **dependency-w05-r10** confirms a validated sequence: `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`. However, this may conflict with logical prerequisites (e.g., `form_core` likely preceding `treat_core`).  
- **product-assembly-delivery-workflow** emphasizes strict sequential dependencies and verification of intermediate outputs.  
- **dependency-w05-r01** suggests `treat_core` can be executed directly if no prior processing exists, but this may require `form_core` in other contexts.  

## Execution Checklist  
1. **Form Core**  
   - Use `form_core` to produce `output:form_core` (required for subsequent steps).  
   - Confirm output availability via `inspect`.  

2. **Treat Core**  
   - Use `treat_core` to produce `output:treat_core`.  
   - Ensure `output:form_core` is present (from Step 1).  

3. **Shape Joint**  
   - Use `shape_joint` to produce `output:shape_joint`.  

4. **Calibrate Bench**  
   - Use `calibrate_bench` to produce `output:calibrate_bench`.  

5. **Assemble Unit**  
   - Use `assemble_unit` to produce `output:assemble_unit`.  

6. **Tune Unit**  
   - Use `tune_unit` to produce `output:tune_unit`.  

7. **Package Unit**  
   - Use `package_unit` to produce `output:package_unit`.  

8. **Deliver Product**  
   - Use `deliver` to submit the product for acceptance.  
   - Ensure all required outputs (`form_core`, `treat_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present via `inspect`.  

## Cautions  
- **Single-Use Processing**: Repeating any operation (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- **Output Dependencies**: Ensure all prerequisites (e.g., `form_core` before `treat_core`) are completed before proceeding.  
- **Resource Efficiency**: Minimize calls by verifying outputs via `inspect` before proceeding to avoid redundant steps.  
- **Sequence Flexibility**: While `calibrate_bench` and `assemble_unit` may be reordered, strict dependencies (e.g., `form_core` → `treat_core`) must be respected.  

Current observations and environment feedback always override this skill.