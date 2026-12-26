# Install Required Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) to achieve the required outputs, ensuring dependencies are met and resources are managed efficiently.

## Possible Strategies
1. **Inspect Current State**: Verify available outputs and required components.
2. **Install Missing Components**: Install Preview and Print, ensuring prerequisites (Text, Raster) are met.
3. **Submit When Ready**: Finalize the work order after all required outputs are confirmed.

## Retrieved Lessons
- **Dependency-Driven Installation**: Install components in validated sequences, ensuring prerequisites are met (e.g., Text and Raster for Print).
- **Resource Management**: Use work units sparingly and avoid reinstalling already-ready components.
- **Single-Use Installations**: Follow dependency rules strictly to prevent image voiding.

## Execution Checklist
1. **Inspect**: Use `inspect` to confirm current available outputs and remaining resources.
2. **Install Text**: If not already ready, install `install_text` to satisfy Print prerequisites.
3. **Install Raster**: If not already ready, install `install_raster` to satisfy Print prerequisites.
4. **Install Preview**: Install `install_preview` if not already ready.
5. **Install Print**: Install `install_print` only after Text and Raster are confirmed as ready.
6. **Submit**: Use `submit_installation` when `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Dependency Violations**: Avoid installing Print without Text and Raster, as this voids the image.
- **Resource Constraints**: Track work units and calls to minimize usage.
- **Premature Submission**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are explicitly available.
- **Reinstallation Risk**: Do not reinstall already-ready components (e.g., `export_ready`).

Current observations and environment feedback always override this skill.