# Export Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve `export_ready` when `text_ready` is already available, minimizing unnecessary steps while adhering to dependency rules.

## Possible Strategies
1. Verify `text_ready` is available in `available_outputs` (already satisfied by starting_stock)
2. Directly install `export_ready` using `install_export` since `text_ready` is a prerequisite
3. Submit the completed workstation once `export_ready` is confirmed

## Retrieved Lessons
- **runtime-glyph-font-text-installation**: Establishes that `text_ready` depends on prior components but is already satisfied in this context
- **dependency-cu08-cu08-r11**: Confirms direct installation of required output (`export_ready`) is valid when `text_ready` is present
- **dependency-cu08-cu08-r01**: Validates that `text_ready` is a prerequisite for `export_ready` and should be confirmed before installation

## Execution Checklist
- [inspect] Confirm `text_ready` is in `available_outputs` (already satisfied by starting_stock)
- [install_export] Install Export component to produce `export_ready`
- [submit_installation] Submit the workstation with `export_ready` as the final output

## Cautions
- Assumes `text_ready` is sufficient prerequisite for `export_ready`; verify `available_outputs` before installation
- Avoid installing unnecessary components (e.g., `layout`, `pdf`) that consume work units without contributing to the required output
- Submission is only valid when `export_ready` is confirmed in `available_outputs`

Current observations and environment feedback always override this skill.