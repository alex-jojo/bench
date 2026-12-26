# Preview and Print Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation immediately when both `preview_ready` and `print_ready` are confirmed in the starting stock, as no installations are required.

## Possible Strategies
- Verify `preview_ready` and `print_ready` are present in `available_outputs` using `inspect`.
- Submit the work order directly since both required outputs are already available in the starting stock.

## Retrieved Lessons
- **dependency-cu10-cu10-r13 (Print Installation Final Step)**: Confirms `print_ready` is already available in the starting stock and requires no additional installation.
- **dependency-cu10-cu10-r11 (Preview Readiness)**: Confirms `preview_ready` is included in the starting stock and does not require installation.
- **dependency-cu10-cu10-r06 (Glyph Installation Dependency)**: Reinforces that components in starting_stock do not need reinstallation to avoid voiding the image.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`:
   - Ensure no missing prerequisites for either component.
   - Verify `available_outputs` includes both required outputs.
2. **Submit Installation**: Execute `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Do not install** `preview_ready` or `print_ready` since they are already in starting_stock. Installing them would void the image.
- **Avoid unnecessary actions** that could consume work units or trigger errors.
- **Verify prerequisites** explicitly via `inspect` before submission to ensure no hidden dependencies are missing.

Current observations and environment feedback always override this skill.