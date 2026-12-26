# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing steps are required, using the core-forming station.

## Possible Strategies
Apply the `form_core` tool directly since no inputs are needed and the target output is available as a standalone operation.

## Retrieved Lessons
- **direct-tool-application**: Apply tools when inputs are available in starting_stock. Although `treat_core` is typically a prerequisite, this scenario assumes it is not required.
- **dependency-w10-r02**: Core formation can be done directly when no prerequisites are needed, aligning with the empty starting_stock.

## Execution Checklist
1. **Call `form_core`** to produce the formed core output.
2. **Verify** the `output:form_core` is in `available_outputs` after processing.
3. **Submit** the completed work order using `finish_work_order` for local completion.

## Cautions
- Assumes no hidden prerequisites; verify output availability after processing.
- If `form_core` fails due to missing prerequisites (e.g., `calibrate_bench`), re-evaluate dependencies using `inspect`.
- Ensure sufficient work units (24 available) and calls (32 remaining) for successful execution.

Current observations and environment feedback always override this skill.