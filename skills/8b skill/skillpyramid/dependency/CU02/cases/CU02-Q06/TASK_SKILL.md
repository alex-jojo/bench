# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the workstation delivery requirements, ensuring all prerequisites are fulfilled before installation.

## Possible Strategies
Install required components in sequence, verifying prerequisites from starting_stock and using sequential dependency checks. Prioritize installing prerequisite components (text, layout, screen) for Preview before installing Preview itself. Install Export and Print directly if no dependencies are required.

## Retrieved Lessons
- **Sequential Dependency Chain**: Install prerequisite components (text, layout, screen) before target components (preview) to avoid voiding the image.
- **Font Independence**: Font installation can succeed independently if prerequisites (runtime, glyph) are already present.
- **Preview Readiness**: Preview requires runtime, glyph, font, text, layout, and screen components to be installed sequentially.

## Execution Checklist
1. **Inspect Initial State**: Confirm `font_ready`, `glyph_ready`, and `runtime_ready` are present from starting_stock.
2. **Install Prerequisites for Preview**:
   - Install `text_ready` if not already present.
   - Install `layout_ready` if not already present.
   - Install `screen_ready` if not already present.
3. **Install Preview**: Execute `install_preview` only after all prerequisites for `preview_ready` are confirmed.
4. **Install Export**: Execute `install_export` directly if no dependencies are required.
5. **Install Print**: Execute `install_print` directly if no dependencies are required.
6. **Submit Installation**: Use `submit_installation` only when `export_ready`, `preview_ready`, and `print_ready` are all in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Installing a component with missing prerequisites voids the image. Verify all dependencies before installation.
- **Work Unit Limits**: Each installation consumes one work unit. Ensure sufficient units (11 available) for all steps.
- **Order Sensitivity**: Reordering installations may fail if dependencies are unmet. Follow the sequence: prerequisites → target components.
- **Submission Validity**: Submit only when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.