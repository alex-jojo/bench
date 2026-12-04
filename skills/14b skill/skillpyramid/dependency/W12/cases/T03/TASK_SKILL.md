# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for the assembly-station output (output:assemble_unit) when no prior processing is indicated in starting_stock.

## Possible Strategies
Execute the assemble_unit operation directly since no prerequisites are explicitly required by the target output. Validate output availability before submission.

## Retrieved Lessons
- **dependency-w12-r13**: Assemble-Unit Prerequisite Dependency (confirms form_core is a prerequisite in some contexts, but starting_stock indicates none are present here)
- **prerequisite-dependency-management**: Ensures sequential dependencies are validated (confirms need to check for hidden dependencies despite starting_stock claims)

## Execution Checklist
1. Use `inspect` to confirm starting_stock has no prior outputs (e.g., `output:form_core`, `output:treat_core`).
2. Execute `assemble_unit` to produce `output:assemble_unit` (no prerequisites required by the tool's description).
3. Use `inspect` again to verify `output:assemble_unit` is available in `available_outputs`.
4. Submit via `finish_work_order` once the required output is confirmed.

## Cautions
- Verify no hidden dependencies exist despite starting_stock claims (e.g., `form_core` might be required in some configurations).
- Ensure `work_units` (24 available) are sufficient for processing (1 unit required for `assemble_unit`).
- Confirm `finish_work_order` is the correct submission tool for a local order targeting `output:assemble_unit`.

Current observations and environment feedback always override this skill.