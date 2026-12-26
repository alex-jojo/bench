# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for `output:assemble_unit` when starting stock contains no prior processing.

## Possible Strategies
Directly execute the `assemble_unit` tool to generate the required output since no prerequisites are explicitly listed in the starting_stock declaration.

## Retrieved Lessons
- **form-core-output**: Demonstrates processing flow for core formation, though not required here
- **dependency-w06-r05**: Suggests potential core reuse patterns for assembly tasks, but no explicit dependencies are required in this case

## Execution Checklist
1. Confirm `assemble_unit` is available in the action space
2. Verify sufficient work_units (1 unit consumed)
3. Execute `assemble_unit` to generate `output:assemble_unit`
4. Use `finish_work_order` to submit the completed workpiece

## Cautions
- Ensure no hidden prerequisites exist in the starting_stock declaration (explicitly stated as "No listed processing operation has been performed")
- Verify work_units are sufficient before executing processing tools
- Avoid redundant operations that could scrap the workpiece (e.g., repeating `assemble_unit` after completion)

Current observations and environment feedback always override this skill.