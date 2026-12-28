# Product Delivery Sequence with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and deliver a qualified product using pre-supplied components (treated core, activated joint, formed core) through sequential processing steps.

## Possible Strategies
1. **Assemble Unit**: Use the pre-supplied formed core and activated joint to run the `assemble_unit` tool.
2. **Tune Unit**: Process the assembled unit with the `tune_unit` tool.
3. **Package Unit**: Package the tuned unit using the `package_unit` tool.
4. **Deliver Product**: Submit the packaged unit for delivery via the `deliver` tool.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Emphasizes sequential processing with validated prerequisites.
- **sequential-assembly-validation-workflow**: Highlights the necessity of completing all required steps in order.
- **dependency-w03-r08**: Confirms that the sequence `assemble_unit`, `tune_unit`, `package_unit` is sufficient when starting with pre-supplied components.

## Execution Checklist
1. **Run assemble_unit**: 
   - Inputs: formed core (pre-supplied), activated joint (pre-supplied).
   - Output: `assemble_unit`.
   - Confirm availability of required inputs before execution.

2. **Run tune_unit**: 
   - Input: assembled unit (output from `assemble_unit`).
   - Output: `tune_unit`.
   - Ensure the assembled unit is available and valid.

3. **Run package_unit**: 
   - Input: tuned unit (output from `tune_unit`).
   - Output: `package_unit`.
   - Validate the tuned unit meets requirements before packaging.

4. **Run deliver**: 
   - Input: packaged unit (output from `package_unit`).
   - Output: `delivered`.
   - Confirm all required outputs are present and valid.

## Cautions
- **Prerequisite Validation**: Ensure all inputs for each step are available before proceeding. Missing prerequisites will scrap the workpiece.
- **No Redundancy**: Avoid reprocessing already available outputs (e.g., `treat_core` or `form_core` are pre-supplied but not required for this sequence).
- **Single-Use Processing**: Repeating completed operations or missing prerequisites permanently ends the order.
- **Final Submission**: Only use `deliver` when all required outputs (`assemble_unit`, `package_unit`, etc.) are validated.

Current observations and environment feedback always override this skill.