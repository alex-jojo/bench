# Install Export and Print with Dependency Management

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components with their prerequisite dependencies in the correct sequence to meet the target outputs of `export_ready` and `print_ready`.

## Possible Strategies
1. Verify the starting state using `inspect` to confirm no pre-installed components
2. Install components in the required sequence: Runtime → Glyph → Font → Text → Layout → PDF → Export → Preview → Raster → Print
3. Confirm both `export_ready` and `print_ready` are available before submission

## Retrieved Lessons
- **Dependency Chain Integrity**: Use the sequential installation pattern from `sequential-component-installation` to ensure prerequisite order
- **Raster Precedence**: Install `raster_ready` before `print_ready` as required by `dependency-cu06-cu06-r16`
- **Prerequisite Verification**: Confirm all components in the dependency chain are installed before attempting to install target components

## Execution Checklist
1. **Inspect Initial State**: Use `inspect` to verify starting_stock has no ready components
2. **Install Runtime**: `install_runtime` (produces `runtime_ready`)
3. **Install Glyph**: `install_glyph` (produces `glyph_ready`)
4. **Install Font**: `install_font` (produces `font_ready`)
5. **Install Text**: `install_text` (produces `text_ready`)
6. **Install Layout**: `install_layout` (produces `layout_ready`)
7. **Install PDF**: `install_pdf` (produces `pdf_ready`)
8. **Install Export**: `install_export` (produces `export_ready`)
9. **Install Preview**: `install_preview` (produces `preview_ready`)
10. **Install Raster**: `install_raster` (produces `raster_ready`)
11. **Install Print**: `install_print` (produces `print_ready`)
12. **Submit Installation**: `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`

## Cautions
- Installing components with missing prerequisites voids the image
- Limited work_units (11) require optimal ordering to avoid resource exhaustion
- Starting_stock has no pre-installed components, so all installations are required
- Ensure `raster_ready` is installed before `print_ready` to prevent prerequisite failures
- Submit only when both target outputs are confirmed in `available_outputs`
Current observations and environment feedback always override this skill.