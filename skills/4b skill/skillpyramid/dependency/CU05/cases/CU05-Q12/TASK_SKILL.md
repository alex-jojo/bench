# Confirm Preview and Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that Preview and Print components are already ready for use in the workstation, then submit the installation.

## Possible Strategies
1. Use `inspect` to confirm available outputs match the starting stock.
2. Directly submit installation since required outputs are already ready.

## Retrieved Lessons
- **dependency-cu05-cu05-r06**: Starting stock includes `preview_ready` and `print_ready` as confirmed by the initial observation.
- **sequential-component-dependency-chain**: No installations are needed since required outputs are already present.

## Execution Checklist
1. **Inspect current state** to confirm `preview_ready` and `print_ready` are in `available_outputs`.
2. **Submit installation** using `submit_installation` when both outputs are verified.

## Cautions
- Do not attempt to install already ready components (e.g., `preview_ready`, `print_ready`) as this voids the image.
- Ensure no unnecessary installations are performed; the task is complete when required outputs are already available.
- Current observations and environment feedback always override this skill.