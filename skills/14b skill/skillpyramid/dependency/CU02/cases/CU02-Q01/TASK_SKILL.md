# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components on a workstation where runtime, font, glyph, and text components are already available.

## Possible Strategies
1. Verify that runtime_ready is already present (from starting_stock).
2. Install Export component using install_export.
3. Install Preview component using install_preview.
4. Submit when both export_ready and preview_ready are available.

## Retrieved Lessons
- **runtime-installation-prerequisite**: Confirms that runtime_ready is already installed and available in the starting_stock.
- **dependency-cu02-cu02-r08**: Suggests that Export installation may require intermediate components like Layout or PDF, but these are not explicitly required for this task.
- **dependency-cu02-cu02-r18**: Indicates that Preview installation may have hidden dependencies, but the task focuses on direct installation of required outputs.

## Execution Checklist
1. **Verify Prerequisites**: Confirm that runtime_ready is available in the starting_stock (already provided).
2. **Install Export**: Execute `install_export` to produce `export_ready`. This is a single-use action; attempting it again will void the image.
3. **Install Preview**: Execute `install_preview` to produce `preview_ready`. Ensure that no prerequisites are missing (e.g., Layout, Print, or Export itself) based on the task's requirements.
4. **Submit**: Once both `export_ready` and `preview_ready` are confirmed via inspection, execute `submit_installation` to complete the work order.

## Cautions
- Avoid reinstalling components that are already ready (e.g., runtime_ready, font_ready, glyph_ready, text_ready) as this will void the image.
- Ensure sufficient work_units are available for installation attempts (current resource: 11 work_units).
- Do not install components with unmet prerequisites (e.g., Preview may require Export or other unlisted dependencies). Use inspection to verify readiness before installation.
- Submit immediately when both required outputs are ready to avoid unnecessary installations that may void the image.

Current observations and environment feedback always override this skill.