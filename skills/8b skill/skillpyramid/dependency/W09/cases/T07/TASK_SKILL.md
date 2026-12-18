# Produce Tuning-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` directly using the tuning station when treated_core and formed_core are already available in starting_stock.

## Possible Strategies
1. Confirm availability of `treated_core` and `formed_core` via inspection.
2. Execute the `tune_unit` tool directly since no additional dependencies are required.
3. Submit the completed workpiece using `finish_work_order` for local target acceptance.

## Retrieved Lessons
- **dependency-w09-r07**: Direct tool execution for required operations when prerequisites are confirmed.
- **dependency-w09-r16**: Use inspection to confirm prerequisites before executing `tune_unit`.

## Execution Checklist
1. **Inspect** the workpiece to verify `treated_core` and `formed_core` are in `available_outputs`:
   - Command: `inspect`
   - Verify: `output:treat_core` and `output:form_core` are listed in `available_outputs`
2. **Execute `tune_unit`** to produce the target output:
   - Command: `tune_unit`
   - Consumes: 1 work unit
   - Ensures: `output:tune_unit` is generated
3. **Submit** via `finish_work_order` to complete the local target:
   - Command: `finish_work_order`
   - Consumes: 1 call

## Cautions
- Assumes `treated_core` and `formed_core` are already available in starting_stock.
- Requires remaining_calls ≥ 2 to execute `tune_unit` and submission.
- Verify inspection confirms no missing prerequisites before executing `tune_unit`.