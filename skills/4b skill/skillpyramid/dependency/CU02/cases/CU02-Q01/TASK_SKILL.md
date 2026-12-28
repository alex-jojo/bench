# Install Export and Preview

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in sequence to achieve the target outputs of `export_ready` and `preview_ready`.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` and `preview_ready` are not already present.
2. **Install the Export component** first, as it is required for the target output.
3. **Install the Preview component** next, ensuring no prerequisites are missing.
4. **Submit the workstation** once both components are ready.

## Retrieved Lessons
- **Component Installation Sequencing**: Install components in the correct order to avoid voiding the image (e.g., install Export before Preview if dependencies exist).
- **Prerequisite Validation**: Ensure no components are installed without required prerequisites (e.g., `runtime_ready` is already present, so no conflict).
- **Single-Use Rule**: Installing a component that is already ready voids the image, so confirm readiness before installation.

## Execution Checklist
1. **Inspect** the workstation to verify `export_ready` and `preview_ready` are not already present.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Preview** using `install_preview` to produce `preview_ready`.
4. **Submit** the workstation using `submit_installation` once both outputs are confirmed.

## Cautions
- **Resource Management**: Install only the necessary components to preserve work units and release candidates.
- **Dependency Check**: If `install_preview` requires additional components (e.g., `layout_ready`), ensure they are already installed.
- **Submission Timing**: Submit only when both `export_ready` and `preview_ready` are confirmed in `available_outputs`.
- **Invalid Actions**: Avoid installing components that are already ready or lack prerequisites, as this voids the image.

Current observations and environment feedback always override this skill.