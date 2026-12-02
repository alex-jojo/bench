# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components to achieve the target output, ensuring no prerequisites are missing and adhering to single-use installation rules.

## Possible Strategies
1. **Inspect Current State**: Verify that `export_ready` and `preview_ready` are not already present in `available_outputs`.
2. **Install Required Components**: Execute `install_export` and `install_preview` in sequence, ensuring each installation is valid (no missing prerequisites).
3. **Submit Upon Completion**: Use `submit_installation` only after both `export_ready` and `preview_ready` are confirmed in `available_outputs`.

## Retrieved Lessons
- **sequential-component-installation-with-dependency-chains**: Install components directly since no dependencies are required for `export_ready` or `preview_ready`.
- **dependency-cu05-cu05-r19**: Verify that no prerequisites are missing before installation, and ensure work units are sufficient.

## Execution Checklist
1. **Inspect**: Confirm `export_ready` and `preview_ready` are not in `available_outputs`.
2. **Install Export**: Execute `install_export` to produce `export_ready`.
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`.
4. **Submit**: Use `submit_installation` only when both `export_ready` and `preview_ready` are explicitly present in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist before installing `export_ready` or `preview_ready`.
- **Single-Use Rule**: Installing a component already ready or with missing prerequisites voids the image.
- **Order Independence**: Install `export_ready` and `preview_ready` in any order, as they do not depend on each other.
- **Resource Management**: Monitor `work_units` to avoid exhausting them before submission.

Current observations and environment feedback always override this skill.