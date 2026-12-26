# Export Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `export_ready` component for a workstation delivery while ensuring all prerequisite dependencies are satisfied.

## Possible Strategies
1. Use the `inspect` tool to verify current available outputs and resources
2. Install `export_ready` only if no prerequisites are missing
3. Submit the completed workstation using `submit_installation` when `export_ready` is confirmed

## Retrieved Lessons
- Leverage dependency validation patterns from similar component installations (e.g., text_ready, layout_ready)
- Confirm prerequisites through inspection before installing components
- Submit only when the required_output is explicitly ready

## Execution Checklist
1. Use `inspect` to read available_outputs and verify no missing prerequisites for Export installation
2. If prerequisites are satisfied, execute `install_export` to produce `export_ready`
3. Confirm `export_ready` is in available_outputs through inspection
4. Execute `submit_installation` to complete the work order

## Cautions
- Installing Export without proper dependency validation may void the image
- Must confirm all prerequisites are satisfied before installation
- Submission should only occur when `export_ready` is explicitly confirmed in available_outputs
- Inspect first to avoid redundant installations and resource waste

Current observations and environment feedback always override this skill.