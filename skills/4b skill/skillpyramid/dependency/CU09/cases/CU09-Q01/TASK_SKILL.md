# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in sequence to achieve the required outputs of `export_ready` and `preview_ready`, leveraging standardized sequential installation patterns.

## Possible Strategies
1. Confirm that `export_ready` and `preview_ready` are not already available.
2. Install `install_export` to produce `export_ready`.
3. Install `install_preview` to produce `preview_ready`.
4. Submit the work order when both components are ready.

## Retrieved Lessons
- **sequential-component-installation**: Use a standardized workflow for ordered installations to ensure prerequisites are met.
- **dependency-cu09-cu09-r19**: Delegate sequential tasks to a reusable atomic capability for component installation.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm `export_ready` and `preview_ready` are not already present.
2. **Install** `install_export` if `export_ready` is not ready. This produces `export_ready`.
3. **Install** `install_preview` if `preview_ready` is not ready. This produces `preview_ready`.
4. **Submit** the work order using `submit_installation` when both `export_ready` and `preview_ready` are confirmed in available_outputs.

## Cautions
- Avoid installing already-ready components to prevent voiding the image.
- Ensure sufficient work units are available for installations (each install consumes one work unit).
- Submit only when both required outputs are confirmed as ready.
- If any installation fails due to missing prerequisites, the image is voided and the work order ends.

Current observations and environment feedback always override this skill.