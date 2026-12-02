# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components in a dependency-driven sequence to meet the workstation's required outputs of `preview_ready` and `print_ready`, starting from the provided initial state.

## Possible Strategies
1. Validate the current state of available outputs and required components.
2. Install missing components in a validated sequence that respects dependencies.
3. Submit the work order only when both `preview_ready` and `print_ready` are confirmed.

## Retrieved Lessons
- **Dependency-Driven Installation**: Ensure all prerequisites are installed before installing a component (e.g., `runtime`, `glyph`, `font` for `print_ready`).
- **Component Sequence Validation**: Install components in a validated order (e.g., `text`, `raster`, `layout`, `pdf`, `screen` for `preview_ready`).
- **Single-Use Installations**: Avoid reinstalling already-ready components to prevent voiding the image.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm available outputs (`font_ready`, `glyph_ready`, `runtime_ready`) and remaining resources.
2. **Install Missing Prerequisites**:
   - Install `install_text` (required for `print_ready` and `preview_ready`).
   - Install `install_raster` (required for `print_ready`).
3. **Install Preview Dependencies**:
   - Install `install_layout`.
   - Install `install_pdf`.
   - Install `install_screen`.
4. **Install Preview**: Use `install_preview` after all dependencies are installed.
5. **Install Print**: Use `install_print` after `text` and `raster` are installed.
6. **Submit**: Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Avoid Reinstalling Ready Components**: Installing a component that is already ready voids the image.
- **Manage Work Units**: Each installation consumes one work unit; ensure sufficient units remain.
- **Dependency Order**: Install components in a validated sequence to avoid missing prerequisites.
- **Submit Only When Ready**: Submit only after all required outputs are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.