# Install Export for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the target output of `export_ready`, ensuring all required components are installed in the correct sequence and no unnecessary installations are performed.

## Possible Strategies
1. **Inspect** the current state of available outputs to confirm whether `export_ready` is already present.
2. **Install** the `install_export` tool if `export_ready` is not already available.
3. **Submit** the workstation once `export_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **dependency-cu01-cu01-r07**: Use a standardized workflow for sequential component installation, though this task only requires `export_ready` and does not depend on other components.
- **dependency-cu01-cu01-r16**: Verify the state of `export_ready` before installation to avoid voiding the image due to missing prerequisites.

## Execution Checklist
1. **Inspect** the current `available_outputs` to check if `export_ready` is already present.
2. If `export_ready` is not present:
   - Use the `install_export` tool to install the Export component.
3. **Submit** the workstation using `submit_installation` once `export_ready` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure no prerequisites are missing before installing `export_ready`. The task starts with `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, which are not prerequisites for `export_ready`.
- **Single-Use Rule**: Installing `export_ready` again is not allowed if it is already ready, as this would void the image.
- **Submission**: Submit only when `export_ready` is confirmed in `available_outputs`. Do not submit prematurely.

Current observations and environment feedback always override this skill.