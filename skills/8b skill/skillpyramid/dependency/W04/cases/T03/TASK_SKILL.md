# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly from raw materials when no prior processing has been performed.

## Possible Strategies
1. Execute the `form_core` tool directly since starting stock has no prior processing
2. Verify completion with `inspect`
3. Submit the completed workpiece using `finish_work_order`

## Retrieved Lessons
- **core-preparation-sequence**: Confirms core formation is a foundational step but not always required
- **dependency-w04-r02**: Directly use `form_core` when no prior processing exists
- **dependency-w04-r06**: Requires core preparation for some workflows but not all

## Execution Checklist
1. Execute `form_core` to produce `output:form_core` (cost: 1 work unit)
2. Use `inspect` to verify `output:form_core` is available in `available_outputs` (cost: 0 work units)
3. Submit completed workpiece using `finish_work_order` (cost: 0 work units)

## Cautions
- Assumes no hidden prerequisites for `form_core`
- Verify starting_stock status before execution
- Ensure sufficient work units (minimum 1 required for `form_core`)
- Does not include optional steps like calibration or tuning

Current observations and environment feedback always override this skill.