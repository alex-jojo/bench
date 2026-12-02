# Confirm and Submit Preview/Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that Preview and Print components are already ready and submit the workstation without additional installations.

## Possible Strategies
1. Use the `inspect` tool to confirm the current state of available_outputs.
2. Since both `preview_ready` and `print_ready` are already present in the starting_stock, proceed directly to submission.

## Retrieved Lessons
- Use `inspect` to verify component statuses.
- Use `submit_installation` when all required outputs are ready.
- Avoid installing redundant components to prevent voiding the image.

## Execution Checklist
1. **Inspect current state**: Run `inspect` to confirm `preview_ready` and `print_ready` are present in `available_outputs`.
2. **Submit workstation**: Execute `submit_installation` to finalize the work order, as all required outputs are already fulfilled.

## Cautions
- No installations are needed as required outputs are already present. Installing redundant components voids the image.
- Always verify component statuses before submission to ensure no missing prerequisites.
- Current observations and environment feedback always override this skill.