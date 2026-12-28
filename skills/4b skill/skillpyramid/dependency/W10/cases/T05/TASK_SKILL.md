# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a validated sequence of tool operations to produce and deliver a qualified product, leveraging pre-existing starting stock and ensuring all acceptance rules are satisfied.

## Possible Strategies
1. **Shape the joint** using the pre-existing activated joint (output: activate_joint) to generate the shaped joint (output: shape_joint).
2. **Assemble the unit** by combining the shaped joint with the pre-existing formed core (output: form_core) and treated core (output: treat_core).
3. **Tune the unit** to finalize adjustments.
4. **Package the unit** for delivery.
5. **Submit for delivery** via the `deliver` tool once all acceptance criteria are met.

## Retrieved Lessons
- **product-production-workflow-framework**: Sequences dependent tool operations in validated order to meet delivery acceptance criteria.
- **dependency-w10-r08**: Confirms that the sequence (activation → shaping → calibration → tuning → packaging → delivery) is sufficient for success.
- **dependency-w10-r02**: Validates that `form_core` is required when `treat_core` is present (as per starting stock).

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` to produce the shaped joint (output: shape_joint).  
   - Prerequisite: Activated joint (output: activate_joint) is already present.  
   - Cost: 1 work unit.  

2. **Assemble the unit**: Run `assemble_unit` to combine the shaped joint and formed core (output: form_core).  
   - Prerequisite: Shaped joint (output: shape_joint) and formed core (output: form_core) are available.  
   - Cost: 1 work unit.  

3. **Tune the unit**: Run `tune_unit` to finalize adjustments.  
   - Prerequisite: Assembled unit (output: assemble_unit) is available.  
   - Cost: 1 work unit.  

4. **Package the unit**: Run `package_unit` to prepare the product for delivery.  
   - Prerequisite: Tuned unit (output: tune_unit) is available.  
   - Cost: 1 work unit.  

5. **Deliver the product**: Run `deliver` to submit the packaged product for acceptance.  
   - Prerequisite: All outputs (shape_joint, assemble_unit, tune_unit, package_unit) are validated.  
   - Cost: 0 work units.  

## Cautions
- **No repeated operations**: Avoid reusing completed steps (e.g., `shape_joint` cannot be rerun after completion).  
- **Prerequisite checks**: Ensure all required inputs (e.g., shaped joint, formed core) are available before proceeding.  
- **Work unit limits**: Total 5 work units are required for this workflow (within the 24 available).  
- **Acceptance validation**: Verify that all outputs in the product’s acceptance rule are present in `available_outputs` before submission.  

Current observations and environment feedback always override this skill.