# Install Export and Print Essential

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve the required outputs `export_ready` and `print_ready` with minimal resource usage.

## Possible Strategies
1. Confirm no pre-existing components are ready (starting_stock is empty).
2. Install the Export component first, then the Print component.
3. Verify both components are ready before submission.

## Retrieved Lessons
- **sequential-component-installation**: Install components in sequence to avoid voiding the image.
- **dependency-cu09-cu09-r13**: Directly install the Print component when `print_ready` is required.

## Execution Checklist
1. **Inspect** the current image to confirm no components are already ready (starting_stock is empty).
2. **Install Export** component using `install_export` to produce `export_ready`.
3. **Install Print** component using `install_print` to produce `print_ready`.
4. **Submit** the work order via `submit_installation` when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- Avoid installing non-required components (e.g., Font, Layout) to save work units.
- Ensure work units are used efficiently (each install consumes 1 unit; 2 installs required).
- Verify `export_ready` and `print_ready` are both present in `available_outputs` before submission.
- Do not attempt to install components with missing prerequisites (e.g., `raster` requires unlisted dependencies).
- Submit only when both required outputs are confirmed.

Current observations and environment feedback always override this skill.