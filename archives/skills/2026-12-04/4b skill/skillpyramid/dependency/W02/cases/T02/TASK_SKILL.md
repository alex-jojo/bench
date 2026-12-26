# Product-Luma Assembly Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for validating product-luma through sequential tool application, ensuring all required outputs are generated and submitted for acceptance.

## Possible Strategies
Follow the core-forming → core-treatment → joint-shaping → joint-activation → assembly → tuning → packaging workflow, ensuring all required outputs are generated and submitted for acceptance.

## Retrieved Lessons
- **product-acceptance-processing-pipeline**: Sequential output dependencies must be followed to avoid scrapping the workpiece.
- **sequential-tool-based-product-validation-framework**: Required outputs (assemble_unit, package_unit) must be validated in sequence.
- **dependency-w02-r07**: Qualified product-luma requires activate_joint, assemble_unit, shape_joint, and tune_unit outputs.

## Execution Checklist
1. **Form Core**  
   - Execute `form_core` to generate `output:form_core`.  
   - Confirm output is available via `inspect`.  

2. **Treat Core**  
   - Execute `treat_core` to generate `output:treat_core`.  
   - Confirm output is available via `inspect`.  

3. **Shape Joint**  
   - Execute `shape_joint` to generate `output:shape_joint`.  
   - Confirm output is available via `inspect`.  

4. **Activate Joint**  
   - Execute `activate_joint` to generate `output:activate_joint`.  
   - Confirm output is available via `inspect`.  

5. **Assemble Unit**  
   - Execute `assemble_unit` to generate `output:assemble_unit`.  
   - Confirm output is available via `inspect`.  

6. **Tune Unit**  
   - Execute `tune_unit` to generate `output:tune_unit`.  
   - Confirm output is available via `inspect`.  

7. **Package Unit**  
   - Execute `package_unit` to generate `output:package_unit`.  
   - Confirm output is available via `inspect`.  

8. **Submit Product**  
   - Use `finish_work_order` to submit the product for acceptance.  

## Cautions
- **Order Dependency**: All steps must be executed in sequence to avoid invalid dependencies or workpiece scrapping.  
- **Resource Management**: Monitor work units (7 required for processing) and calls (7 for steps + 1 for submission).  
- **Inspection**: Always verify output availability via `inspect` before proceeding to the next step.  
- **Submission**: Use `finish_work_order` only when all required outputs (`assemble_unit`, `package_unit`, etc.) are confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.