# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct output production for tuning-station when starting_stock contains no prior processing outputs

## Possible Strategies
1. Validate prerequisites using shared validation logic
2. Execute tune_unit directly if no dependencies are required
3. Submit result via finish_work_order once output:tune_unit is available

## Retrieved Lessons
- prerequisite-validation-for-processing-steps: Verify required outputs/dependencies are available before executing any processing step
- dependency-w03-r07: Direct Tuning-Station Output Production with Prerequisite Validation (confirms tune_unit can be executed directly when no dependencies are required)

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains no prior outputs and no prerequisites are required for `tune_unit`
2. Execute `tune_unit` to produce the required output:tune_unit
3. Use `inspect` to verify output:tune_unit is available in available_outputs
4. Submit result via `finish_work_order`

## Cautions
- Assumes `tune_unit` has no hidden prerequisites not mentioned in tool definitions
- If environment feedback indicates missing dependencies, this approach will fail
- Always confirm via `inspect` before executing critical steps to avoid workpiece scrapping
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece

Current observations and environment feedback always override this skill.