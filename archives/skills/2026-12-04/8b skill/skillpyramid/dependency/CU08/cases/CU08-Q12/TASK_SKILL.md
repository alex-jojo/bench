# Preview and Print Workstation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify `preview_ready` and `print_ready` are available in `available_outputs` and submit the workstation when requirements are met.

## Possible Strategies
1. Directly confirm required outputs are already present in starting_stock
2. Use inspection to validate output availability before submission

## Retrieved Lessons
- **dependency-cu08-cu08-r11**: Install required outputs directly when they are explicitly listed (e.g., `preview_ready` and `print_ready`). Submission is valid when these outputs are confirmed.
- **dependency-cu08-cu08-r03**: Validate component readiness by checking `available_outputs` rather than installing redundant components.
- **runtime-glyph-font-text-installation**: Use inspection to verify output availability instead of installing unnecessary dependencies.

## Execution Checklist
- [inspect] Confirm `preview_ready` and `print_ready` are in `available_outputs` (already in starting_stock)
- [submit_installation] Submit the workstation when both required outputs are confirmed available

## Cautions
- Do not install `preview` or `print` components if they are already in starting_stock
- Ensure no missing prerequisites for required_output (already satisfied by starting_stock)
- Verify `available_outputs` contains both `preview_ready` and `print_ready` before submission

Current observations and environment feedback always override this skill.