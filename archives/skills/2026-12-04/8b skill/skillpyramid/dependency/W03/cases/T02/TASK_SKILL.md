# Tuning-Station Direct Execution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by directly executing the `tune_unit` tool when no prerequisites are required, based on the starting stock state.

## Possible Strategies
1. Execute the `tune_unit` tool directly since no prior processing operations are listed in starting_stock
2. Verify output availability via inspection
3. Submit the completed work order using `finish_work_order`

## Retrieved Lessons
- **dependency-w03-r15**: Confirms direct execution of `tune_unit` is valid when all prerequisites are met
- **direct-tool-execution**: Establishes pattern for atomic tool execution without prerequisites
- **product-luma-assembly**: Demonstrates valid use of `finish_work_order` for submission

## Execution Checklist
- [ ] Execute `tune_unit` tool (consumes 1 work unit)
- [ ] Run `inspect` to verify `output:tune_unit` in available_outputs
- [ ] Submit work order using `finish_work_order` (costs 0 work units)

## Cautions
- Assumes starting_stock explicitly states no prior operations (as per observation)
- Requires 1 work unit for direct tool execution
- No hidden prerequisites assumed, but verify through inspection after execution
- Submission via `finish_work_order` is the correct tool for this target

Current observations and environment feedback always override this skill.