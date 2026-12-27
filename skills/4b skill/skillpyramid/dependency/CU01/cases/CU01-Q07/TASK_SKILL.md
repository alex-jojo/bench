# Install Export and Print for Workstation Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in sequence to achieve the required outputs `export_ready` and `print_ready` while adhering to single-use installation rules and resource constraints.

## Possible Strategies
1. **Inspect** the current state to confirm no prerequisites are missing.
2. **Install Export** to produce `export_ready`.
3. **Install Print** to produce `print_ready`.
4. **Submit** when both outputs are confirmed.

## Retrieved Lessons
- **Sequential installation**: Use `sequential-component-installation` for ordered execution (though not strictly required here).
- **Prerequisite validation**: Ensure no missing dependencies (e.g., `runtime`, `glyph`, `raster`) are required for `print_ready` (assumed not needed per task constraints).
- **Resource management**: Track work units and avoid voiding the image via redundant installations.

## Execution Checklist
1. **Inspect** the current image to confirm no components are already ready (`available_outputs` is empty).
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Verify** `export_ready` is added to `available_outputs`.
4. **Install Print** using `install_print` to produce `print_ready`.
5. **Verify** `print_ready` is added to `available_outputs`.
6. **Submit** using `submit_installation` when both `export_ready` and `print_ready` are confirmed.

## Cautions
- **Avoid redundant installations**: Do not install components outside the required sequence (e.g., `runtime`, `glyph`).
- **Work unit constraints**: Ensure sufficient work units (11 available) for installations.
- **Voiding risk**: Installing a component with missing prerequisites (e.g., `print` without `runtime`) voids the image. Confirm no dependencies are required.
- **Submission**: Only submit when both required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.