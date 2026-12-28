# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow to produce a qualified product-luma by executing core-forming, core-treatment, joint-shaping, joint-activation, assembly, tuning, and packaging in sequence, ensuring all prerequisites are met before proceeding.

## Possible Strategies
1. **Core Processing**: Start with core-forming (form_core) using the treated core (treat_core) from starting stock.  
2. **Joint Preparation**: Shape the joint (shape_joint) using the activated joint (activate_joint) from starting stock.  
3. **Assembly**: Assemble the unit (assemble_unit) and tune it (tune_unit) to prepare for packaging.  
4. **Final Packaging**: Package the completed unit (package_unit) to meet delivery requirements.  
5. **Submission**: Use finish_work_order to submit the final product when all outputs are validated.

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Emphasizes core-forming → assembly sequence with toolchain dependencies.  
- **dependency-w02-r18**: Requires all outputs in the product-luma acceptance rule (e.g., assemble_unit, package_unit).  

## Execution Checklist
1. **Core-Forming**:  
   - Check if `treat_core` is available in starting stock.  
   - Execute `form_core` to produce `output:form_core`.  
   - Verify `form_core` is in `available_outputs`.  

2. **Core-Treatment**:  
   - Confirm `treat_core` is already in starting stock.  
   - No additional steps required if `treat_core` is pre-existing.  

3. **Joint-Shaping**:  
   - Check if `activate_joint` is in starting stock.  
   - Execute `shape_joint` to produce `output:shape_joint`.  
   - Verify `shape_joint` is in `available_outputs`.  

4. **Assembly**:  
   - Use `assemble_unit` to combine core and joint components.  
   - Execute `tune_unit` to finalize assembly.  
   - Ensure `assemble_unit` and `tune_unit` outputs are available.  

5. **Packaging**:  
   - Execute `package_unit` to prepare the product for delivery.  
   - Verify `package_unit` is in `available_outputs`.  

6. **Submission**:  
   - Confirm all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `package_unit`) are present.  
   - Use `finish_work_order` to submit the product-luma.  

## Cautions
- **Resource Management**: Ensure work_units are sufficient for all steps (each processing step costs 1 work unit).  
- **Prerequisite Checks**: Do not proceed to a step if its input is missing (e.g., `form_core` requires `treat_core`).  
- **No Repeats**: Repeating completed operations scraps the workpiece.  
- **Acceptance Rules**: Product-luma requires all outputs in its acceptance rule (e.g., `package_unit` is mandatory for delivery).  
- **Work Unit Limit**: With 24 work units available, prioritize steps that minimize calls.  

Current observations and environment feedback always override this skill.