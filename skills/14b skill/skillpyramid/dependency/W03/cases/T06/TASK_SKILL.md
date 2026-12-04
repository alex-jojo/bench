# Product Assembly and Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product and deliver it using the 'deliver' tool, ensuring all prerequisites are validated and resources are used efficiently

## Possible Strategies
Validate prerequisites for each required processing step, execute the minimal sequence of operations to produce the qualified product, and use the 'deliver' tool when all criteria are met

## Retrieved Lessons
- prerequisite-validation-for-processing-steps: Emphasizes verifying required outputs/dependencies before executing processing steps
- dependency-w03-r10: Demonstrates assembly workflow with joint activation and shaping requirements
- dependency-w03-r07: Shows tuning-station output production with prerequisite validation

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and starting_stock contents
2. Validate prerequisites for `activate_joint` using prerequisite-validation-for-processing-steps
3. Execute `activate_joint` to produce `output:activate_joint`
4. Validate prerequisites for `shape_joint` using prerequisite-validation-for-processing-steps
5. Execute `shape_joint` to produce `output:shape_joint`
6. Validate prerequisites for `assemble_unit` using prerequisite-validation-for-processing-steps
7. Execute `assemble_unit` to produce `output:assemble_unit`
8. Use `deliver` to submit the qualified product when all required outputs are available

## Cautions
- Must avoid repeating completed operations to prevent workpiece scrapping
- Requires careful tracking of work_units expenditure (max 24 available)
- Delivery can only occur after all product acceptance rules are satisfied
- Must respect the single-use nature of processing operations
- Always validate prerequisites before executing any processing step

Current observations and environment feedback always override this skill.