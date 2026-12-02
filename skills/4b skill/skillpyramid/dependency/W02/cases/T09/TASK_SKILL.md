# Product Delivery Assembly Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for validating products through sequential tool application, ensuring all required outputs are generated and submitted for acceptance.

## Possible Strategies
Follow the product-acceptance-processing-pipeline and sequential-tool-based-product-validation-framework to generate required outputs in order, then submit for delivery. Execute tools in the specified sequence to meet acceptance criteria.

## Retrieved Lessons
- **product-acceptance-processing-pipeline**: Ordered output generation (e.g., treat_core → form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit).
- **sequential-tool-based-product-validation-framework**: Step-by-step validation with strict order dependencies.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core`.  
2. **Treat Core**: Run `treat_core` to produce `output:treat_core`.  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.  
4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
5. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`.  
6. **Package Unit**: Run `package_unit` to produce `output:package_unit`.  
7. **Deliver**: Use `deliver` to submit the product for acceptance once all outputs are validated.  

**State Checks**:  
- Ensure `form_core` is completed before `treat_core`.  
- Confirm `shape_joint` is done before `activate_joint`.  
- Verify `assemble_unit` is completed before `package_unit`.  
- Use `inspect` to validate all outputs are present and meet acceptance rules.  

**Verification**:  
- All required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `package_unit`) must be in `available_outputs`.  
- No redundant or missing steps in the tool sequence.  

## Cautions
- Repeating completed operations (e.g., `form_core` again) scraps the workpiece.  
- Missing any required output (e.g., `package_unit`) results in rejection.  
- Calibrate_bench and tune_unit may be optional but are included in some pipelines; ensure they are used if required by acceptance rules.  
- Use `inspect` to confirm outputs before submission.  

Current observations and environment feedback always override this skill.