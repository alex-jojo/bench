# Produce Tuning-Station Output via Direct Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by executing the tuning station tool after confirming prerequisite outputs are available in starting_stock.

## Possible Strategies
1. Verify starting_stock contains `treat_core`, `activate_joint`, and `form_core` via inspection
2. Execute the `tune_unit` tool directly
3. Submit the completed product using `finish_work_order`

## Retrieved Lessons
- Use `inspect` to confirm prerequisite availability before executing tools
- Direct tool execution is valid when all required inputs are confirmed
- Submission requires `finish_work_order` for local targets

## Execution Checklist
- [ ] **Inspect** workpiece to confirm `treat_core`, `activate_joint`, and `form_core` are available in `available_outputs`
- [ ] **Run** `tune_unit` to produce `output:tune_unit` (requires no additional inputs)
- [ ] **Submit** via `finish_work_order` to complete the work order

## Cautions
- Requires starting_stock to include `treat_core`, `activate_joint`, and `form_core`
- No additional processing steps needed since all prerequisites are already present
- Ensure inspection confirms outputs before executing `tune_unit`

Current observations and environment feedback always override this skill.