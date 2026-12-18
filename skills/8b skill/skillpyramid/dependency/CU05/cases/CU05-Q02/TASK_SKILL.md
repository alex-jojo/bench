# Install Export Component Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) as the sole required output when base components (font, glyph, runtime, text) are already available from starting_stock.

## Possible Strategies
1. Confirm base components (font, glyph, runtime, text) are present via inspection
2. Install Export component using `install_export` tool
3. Submit completed installation

## Retrieved Lessons
- **dependency-cu05-cu05-r15**: Use sequential installation for target outputs with base components (applied here as direct installation)
- **base-component-installation**: Standardized sequence for prerequisite satisfaction (base components are already available)
- **core-component-installation**: Sequential dependency resolution (not required here as Export has no additional dependencies)

## Execution Checklist
- **Inspect** available_outputs to confirm base components (font, glyph, runtime, text) are present
- **Install Export** using `install_export` tool (produces `export_ready`)
- **Submit** installation via `submit_installation` when `export_ready` is confirmed

## Cautions
- Assumes no hidden dependencies for Export component
- Verify `available_outputs` before installation to avoid invalid operations
- Installing Export when base components are missing voids the image
- Ensure sufficient work_units (1 available) for installation

Current observations and environment feedback always override this skill.