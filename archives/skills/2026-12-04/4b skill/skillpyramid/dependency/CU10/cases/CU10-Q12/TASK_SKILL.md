# Confirm and Submit Preview/Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure the workstation is submitted with Preview and Print components already ready, leveraging starting stock availability.

## Possible Strategies
1. Inspect the current state to confirm `preview_ready` and `print_ready` are already present in starting stock.
2. Submit the workstation immediately since no installations are required.

## Retrieved Lessons
- **dependency-cu10-cu10-r14**: Starting stock includes `preview_ready` and `print_ready`, eliminating the need for installation.
- **sequential-component-installation-with-dependency-chains**: Submission is triggered only when all required outputs are explicitly ready.

## Execution Checklist
1. **Inspect current state** to verify `preview_ready` and `print_ready` are in `available_outputs` (no installation needed).
2. **Submit installation** via `submit_installation` tool when both outputs are confirmed ready.

## Cautions
- No installations are required as `preview_ready` and `print_ready` are already in starting stock.
- Avoid using `install_preview` or `install_print` tools, as they would void the image per rules.
- Current observations override any assumptions about installation sequences.

Current observations and environment feedback always override this skill.