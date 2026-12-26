# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to fulfill the required outputs `preview_ready` and `print_ready` when they are not already available in the workstation's initial state.

## Possible Strategies
1. **Inspect the current state** to confirm that `preview_ready` and `print_ready` are not already present in `available_outputs`.
2. **Install the Preview component** using `install_preview` if it is not already ready.
3. **Install the Print component** using `install_print` if it is not already ready.
4. **Submit the installation** once both components are confirmed as ready.

## Retrieved Lessons
- **dependency-cu12-cu12-r13**: Install components in sequence to achieve the required output, ensuring no prerequisites are missing.
- **component-installation-dependency-chain**: Follow a dependency-driven sequence to avoid voiding the image.
- **dependency-cu12-cu12-r04**: Manage work units carefully to avoid exhausting resources during installation.

## Execution Checklist
1. **Inspect the workstation** to verify that `preview_ready` and `print_ready` are not already in `available_outputs`.
2. **Install the Preview component** using `install_preview`:
   - Confirm that no prerequisites are missing (e.g., `runtime_ready`, `text_ready` are already present).
   - Ensure there are sufficient work units (at least 1 remaining).
3. **Install the Print component** using `install_print`:
   - Verify that no prerequisites are missing (e.g., `layout_ready`, `raster_ready` are already present).
   - Ensure there are sufficient work units (at least 1 remaining after installing Preview).
4. **Submit the installation** using `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Do not install already ready components** (e.g., `font_ready`, `glyph_ready`) as this voids the image.
- **Check work units** before installation to ensure there are enough remaining for both steps.
- **Avoid prerequisite errors** by confirming that all required components (e.g., `runtime_ready`, `text_ready`) are already in `available_outputs` before installing Preview or Print.
- **Submit only when both outputs are ready** to avoid voiding the image due to incomplete installations.

Current observations and environment feedback always override this skill.