# Direct Assembly-Unit Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the assembly-station output directly when no prior processing operations are required, leveraging the explicitly defined target and available tools.

## Possible Strategies
Use the `assemble_unit` tool directly since no starting_stock processing has been performed and the target output is explicitly defined. No prerequisite processing steps are needed, as confirmed by the starting_stock status.

## Retrieved Lessons
- **sequential-core-processing-workflow-for-qualified-product-assembly**: Direct output available without prerequisite processing
- **sequential-core-processing-schema**: No prerequisites needed for this specific target
- **dependency-w06-r05**: Confirms no prior processing is required for this task

## Execution Checklist
1. Run the assembly station using `assemble_unit` tool (produces `output:assemble_unit`)
2. Submit the completed product via `finish_work_order` tool (requires `output:assemble_unit` to be present)

## Cautions
- No prerequisites are available, so skipping any pre-processing steps is critical to avoid workpiece scrapping
- Ensure `assemble_unit` is executed before any submission to avoid failed operations
- Do not attempt to use other tools (e.g., `treat_core`, `form_core`) as they are not required for this target
- Verify `output:assemble_unit` is present in available_outputs before submission

Current observations and environment feedback always override this skill.