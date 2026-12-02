# Preview and Print Workstation Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify Preview and Print components are ready before final submission in a workstation installation task.

## Possible Strategies
1. Inspect available_outputs to confirm required components are present
2. Submit the installation when all required outputs are verified

## Retrieved Lessons
- Use inspection to validate component readiness (from dependency-cu05-cu05-r12)
- Avoid redundant installations of already available components (from dependency-cu05-cu05-r05)
- Follow submission protocol when all required outputs are confirmed (from common_instructions)

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`
2. **Verify Resource State**: Ensure work_units (11 remaining) and calls (13 remaining) are sufficient for submission
3. **Submit Installation**: Execute `submit_installation` when both required outputs are confirmed available

## Cautions
- Assumes starting_stock components are already available (font_ready, glyph_ready, preview_ready, print_ready, etc.)
- Avoid installing components that are already ready to prevent image voiding
- Submission ends the work order, so ensure all required outputs are confirmed before final step

Current observations and environment feedback always override this skill.