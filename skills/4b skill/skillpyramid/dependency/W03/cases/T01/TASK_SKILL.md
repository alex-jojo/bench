# Product-Solis Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured approach to assembling a product-solis by executing required processing steps in sequence, validating intermediate outputs, and ensuring all required outputs are met before submission.

## Possible Strategies
Follow the dependency chain of core-forming → core-treatment → joint-shaping → assembly → tuning → packaging, ensuring each step's output is validated before proceeding. Use `inspect` to confirm availability of outputs and validate prerequisites.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Sequential processing with prerequisite checks.
- **sequential-assembly-validation-workflow**: Validate outputs before proceeding to next steps.
- **dependency-w03-r11**: Starting stock validation and prerequisite checks.
- **dependency-w03-r02**: `treat_core` is a prerequisite for `form_core`.

## Execution Checklist
1. **Start with core-treatment**:  
   - Execute `treat_core` to generate `output:treat_core` (required for `form_core`).  
   - Use `inspect` to confirm `output:treat_core` is available.  

2. **Form the core**:  
   - Execute `form_core` using `output:treat_core` as input.  
   - Use `inspect` to confirm `output:form_core` is available.  

3. **Shape the joint**:  
   - Execute `shape_joint` using `output:form_core` and `output:activate_joint` (pre-supplied).  
   - Use `inspect` to confirm `output:shape_joint` is available.  

4. **Assemble the unit**:  
   - Execute `assemble_unit` using `output:shape_joint` and `output:calibrate_bench` (pre-supplied).  
   - Use `inspect` to confirm `output:assemble_unit` is available.  

5. **Tune the unit**:  
   - Execute `tune_unit` using `output:assemble_unit`.  
   - Use `inspect` to confirm `output:tune_unit` is available.  

6. **Package the unit**:  
   - Execute `package_unit` using `output:tune_unit`.  
   - Use `inspect` to confirm `output:package_unit` is available.  

7. **Submit for delivery**:  
   - Use `finish_work_order` to submit the final product-solis.  
   - Ensure all required outputs (`output:package_unit`) are present and validated.  

## Cautions
- Missing any prerequisite output (e.g., `output:treat_core` for `form_core`) scraps the workpiece.  
- Work units are single-use; manage them carefully.  
- Repeating completed operations or missing prerequisites permanently ends the order.  
- Always use `inspect` to verify intermediate outputs before proceeding.  
- If `form_core` fails, recheck prerequisites (e.g., `output:treat_core` availability).  
- Ensure all steps follow the required sequence; reordering independent operations is allowed but not required.