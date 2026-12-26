# Product-Orion Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product Assembly with Prerequisite Validation: Assemble a qualified `product-orion` by validating core treatment and joint activation prerequisites, then executing dependent assembly and calibration steps.  

## Possible Strategies  
1. Reuse `core-treatment-activation-validation` to ensure foundational outputs (`output:treat_core`, `output:activate_joint`) are available.  
2. Execute sequential processing steps: core forming, joint shaping, calibration, tuning, assembly, and packaging.  
3. Submit via `finish_work_order` only after all required outputs are confirmed.  

## Retrieved Lessons  
- **dependency-w12-r07**: Confirms that core treatment validation must precede `form_core` and `assemble_unit`.  
- **dependency-w12-r05**: Highlights the need to validate `output:activate_joint` before `shape_joint` execution.  
- **dependency-w12-r19**: Demonstrates that incomplete processing (e.g., missing `package_unit`) leads to `publication_rejected`; all acceptance rule outputs must be present.  

## Execution Checklist  
1. **Prerequisite Validation**:  
   - Reuse `core-treatment-activation-validation` to ensure `output:treat_core` and `output:activate_joint` are available.  
   - Confirm no workpiece scrapping during validation.  

2. **Core Formation**:  
   - Execute `form_core` to produce `output:form_core` (requires `output:treat_core` from prior step).  

3. **Joint Shaping**:  
   - Execute `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint` from prior step).  

4. **Fixture Calibration**:  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`.  

5. **Unit Tuning**:  
   - Execute `tune_unit` to produce `output:tune_unit`.  

6. **Unit Assembly**:  
   - Execute `assemble_unit` to produce `output:assemble_unit`.  

7. **Packaging**:  
   - Execute `package_unit` to produce `output:package_unit`.  

8. **Final Submission**:  
   - Use `inspect` to confirm all required outputs (`output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:assemble_unit`, `output:package_unit`) are present.  
   - Submit via `finish_work_order` if all acceptance criteria are met.  

## Cautions  
- **Single-Use Processing**: Repeating any step (e.g., `form_core`) after completion will scrap the workpiece.  
- **Resource Limits**: Ensure sufficient work units (24 available) and remaining calls (32) to complete all steps.  
- **Prerequisite Order**: `form_core` requires `output:treat_core`; `shape_joint` requires `output:activate_joint`.  
- **Acceptance Rule Compliance**: Missing outputs (e.g., `output:package_unit`) will result in `publication_rejected`.  

Current observations and environment feedback always override this skill.