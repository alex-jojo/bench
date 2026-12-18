# Install Export and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target requirement of having both `export_ready` and `print_ready` outputs available in the work image.

## Possible Strategies
1. Verify the starting stock includes foundational components (font, glyph, layout, raster, runtime, text)
2. Install required prerequisite components in sequence to satisfy dependencies for Export and Print
3. Install Export and Print components in the correct order
4. Submit the completed installation when both required outputs are available

## Retrieved Lessons
- Use sequential-component-installation to ensure prerequisite ordering for Export and Print
- Verify all dependencies are met before installing target components
- Avoid installing duplicate components to prevent image voidance
- Monitor work units and remaining calls to optimize resource usage

## Execution Checklist
1. **Inspect** the available outputs and resources to confirm starting stock:
   - Check if `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready` are present
   - Verify work units (11 available) and remaining calls (13)

2. **Install PDF component** (if not already present):
   - Use `install_pdf` to create `pdf_ready` (required prerequisite for Export)
   - Confirm `pdf_ready` is in `available_outputs` after installation

3. **Install Export component**:
   - Use `install_export` to create `export_ready`
   - Ensure `export_ready` is in `available_outputs` after installation

4. **Install Print component**:
   - Use `install_print` to create `print_ready`
   - Confirm `print_ready` is in `available_outputs` after installation

5. **Submit installation**:
   - Use `submit_installation` when both `export_ready` and `print_ready` are confirmed
   - Ensure no prerequisites are missing and all required outputs are available

## Cautions
- Installing components with missing prerequisites will void the image
- Work units are limited (11 available); optimize installation order to avoid exhaustion
- Do not install duplicate components
- Verify all required outputs are present before submission
- If any installation fails, the image is permanently voided and the order ends