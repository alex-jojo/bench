# Assemble Unit Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output by directly executing the assemble_unit tool when the treated core is available in starting stock.

## Possible Strategies
- Execute the assemble_unit tool directly since the treated core is already present as a prerequisite.
- Submit the output via finish_work_order once the assembly-station output is generated.

## Retrieved Lessons
- **sequential-assembly-process-for-product-manufacturing**: Confirms direct tool execution when prerequisites (treated core) are met.
- **sequential-processing-pattern**: Emphasizes tool order but allows skipping unnecessary steps when prerequisites are already satisfied.

## Execution Checklist
1. Verify the treated core is available in starting stock (confirmed by initial observation).
2. Execute `assemble_unit` to generate the assembly-station output.
3. Confirm the output is present in `available_outputs` via inspection.
4. Submit the completed product using `finish_work_order`.

## Cautions
- Do not attempt other processing steps (e.g., form_core, shape_joint) as they are not required for this target.
- Ensure no reprocessing of completed operations (e.g., re-running assemble_unit after it’s already been executed).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.