# Preview and Print Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that `preview_ready` and `print_ready` are already present in the starting stock and submit the work order upon confirmation.

## Possible Strategies
- Confirm the presence of `preview_ready` and `print_ready` using the `inspect` command.
- Submit the work order immediately if both outputs are confirmed as ready.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Ensures prerequisite checks are performed before installation, though no installation is needed here.
- **dependency-cu10-cu10-r13**: Validates sequential installation patterns, but this task requires no installations.

## Execution Checklist
1. [inspect] Verify that `preview_ready` and `print_ready` are present in available_outputs.
2. [submit_installation] Submit the work image for the requested outputs when both are confirmed as ready.

## Cautions
- No additional installations are required as `preview_ready` and `print_ready` are already in the starting stock.
- If `inspect` reveals missing components, the order must be adjusted, but this scenario assumes all required outputs are pre-installed.
- Submit only when both `preview_ready` and `print_ready` are explicitly present in available_outputs.

Current observations and environment feedback always override this skill.