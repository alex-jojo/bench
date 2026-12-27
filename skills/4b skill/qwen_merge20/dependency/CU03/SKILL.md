

```markdown
# CU03 Skill: Installation and Submission Protocol

## Application Procedure
1. **Inspect** the current image state using `inspect` to determine available outputs and remaining resources.
2. **Install components** in the order required by dependencies, ensuring all prerequisites are met before installation.
3. **Submit** when all required outputs are ready using `submit_installation`.

## Conditional Rules
- **Install only required components**: Install components only if they are missing and necessary for the required output. Do not install components unrelated to the target output.
- **Prerequisite check**: Before installing a component, ensure all required prerequisites are already in `available_outputs`. Failure to do so voids the image and ends the order.
- **Sequence dependencies**: 
  - `export_ready` requires `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and `install_pdf` in sequence.
  - `font_ready` can be achieved by installing `install_font` alone.
  - `glyph_ready` requires `install_runtime` first.
  - `layout_ready` depends on `install_runtime`, `install_glyph`, `install_font`, and `install_text`.
  - `pdf_ready` requires `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_layout`.
  - `print_ready` depends on `install_runtime`, `install_glyph`, `install_font`, and `install_raster`.
  - `preview_ready` requires `install_runtime`, `install_glyph`, `install_font`, `install_raster`, and `install_screen`.
  - `screen_ready` depends on `install_runtime`, `install_glyph`, `install_font`, `install_raster`, and `install_screen`.
  - `text_ready` requires `install_glyph` and `install_font` to be installed first.
- **Single-use installation**: Installing a component that is already ready or missing a prerequisite voids the image and ends the order.
- **Submission**: Submit only when all requested outputs are ready. Submission ends the order immediately.

## Unresolved Cases
- **export_ready**: The missing prerequisite for `install_export` is not identified. It could be `layout_ready`, `pdf_ready`, or another unlisted component.
- **preview_ready**: The prerequisite is unknown. It may depend on `print_ready`, `layout_ready`, or another untracked component.
- **screen_ready**: The missing prerequisite is not explicitly identified in the trajectory, though it could be `layout_ready` or `pdf_ready`.
- **install_screen**: The failure to install `screen_ready` may stem from an unverified dependency not listed in `available_outputs`.
- **install_pdf**: The missing prerequisite is unconfirmed. It could be `layout_ready`, `text_ready`, or another component not explicitly tracked.

## Key Notes
- **Dependency inference**: While some dependencies are explicitly stated (e.g., `runtime_ready` for `glyph_ready`), others are inferred from the sequence of installations.
- **Work order constraints**: The task must be completed with the fewest calls, prioritizing valid installations and avoiding unnecessary steps.
- **System behavior**: Failed installations (e.g., `install_export`, `install_pdf`) void the image and end the order, even if required outputs are met.
```