# Sequential Core Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for assembling core components into the assembly-station output using required processing steps, ensuring all intermediate outputs are produced in sequence.

## Possible Strategies
1. Begin with core formation using the pre-supplied treated core.
2. Activate the joint to prepare it for shaping.
3. Shape the joint to meet assembly requirements.
4. Assemble the core and joint components into the final product.

## Retrieved Lessons
- **hierarchical-sequential-core-joint-assembly**: Requires sequential processing of core and joint operations.
- **sequential-product-assembly**: Emphasizes the necessity of core formation, joint activation, and assembly in order.

## Execution Checklist
1. **Form Core**: Run `form_core` to convert the pre-supplied treated core into a formed core.  
   - Input: `output:treat_core` (pre-supplied).  
   - Output: `output:form_core`.  

2. **Activate Joint**: Run `activate_joint` to prepare the joint for shaping.  
   - Input: No pre-supplied joint; must be activated.  
   - Output: `output:activate_joint`.  

3. **Shape Joint**: Run `shape_joint` to create the shaped joint from the activated joint.  
   - Input: `output:activate_joint` (from Step 2).  
   - Output: `output:shape_joint`.  

4. **Assemble Unit**: Run `assemble_unit` to combine the formed core and shaped joint into the final assembly.  
   - Inputs: `output:form_core` (from Step 1) and `output:shape_joint` (from Step 3).  
   - Output: `output:assemble_unit`.  

5. **Submit**: Use `finish_work_order` to submit the completed assembly-station output.  
   - Requires all intermediate outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`) to be present.  

## Cautions
- **Resource Management**: Ensure sufficient work units (at least 4 for this sequence) and avoid redundant steps.  
- **Prerequisite Order**: Core formation must precede joint activation and shaping.  
- **Final Submission**: Only use `finish_work_order` after all required outputs are confirmed in `available_outputs`.  
- **No Skipping**: Skipping any step (e.g., joint activation) invalidates the workpiece.  

Current observations and environment feedback always override this skill.