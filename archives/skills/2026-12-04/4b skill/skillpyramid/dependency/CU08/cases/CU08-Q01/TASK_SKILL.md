# Install Export and Preview for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components on a workstation to meet the required outputs, ensuring no missing prerequisites and minimal calls.

## Possible Strategies
1. **Inspect the current state** to confirm Export and Preview are not already ready.
2. **Install Export** if not ready, ensuring no missing prerequisites.
3. **Install Preview** if not ready, ensuring no missing prerequisites.
4. **Submit** the installation once both components are ready.

## Retrieved Lessons
- **sequential-component-installation-framework**: Use prerequisite-driven sequences to avoid voiding the image.
- **sequential-component-installation-schema**: Install components in order, verifying prerequisites before installation.
- **dependency-cu08-cu08-r19**: Check for dependencies (e.g., runtime_ready, font_ready) before installing Export/Preview.

## Execution Checklist
1. **Inspect** the current image to verify `export_ready` and `preview_ready` are not already present.
2. If `export_ready` is not present:
   - **Install Export** using `install_export` (produces `export_ready`).
3. If `preview_ready` is not present:
   - **Install Preview** using `install_preview` (produces `preview_ready`).
4. **Submit** the installation using `submit_installation` once both outputs are confirmed.

## Cautions
- **Avoid installing already-ready components** (e.g., `export_ready` or `preview_ready`) to prevent image voiding.
- **Ensure no missing prerequisites** exist for Export or Preview before installation.
- **Submit only when both required outputs are confirmed** (`export_ready` and `preview_ready` are in `available_outputs`).
- **Use the provided tools** (`install_export`, `install_preview`, `submit_installation`) only, as they are the only valid actions in the current action space.