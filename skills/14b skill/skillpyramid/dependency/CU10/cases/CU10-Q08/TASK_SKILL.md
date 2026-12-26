# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring export_ready and print_ready outputs, leveraging existing starting_stock components.

## Possible Strategies
1. Verify existing components (font, glyph, layout, raster, runtime, text) are sufficient for Print installation.
2. Install PDF as prerequisite for Export.
3. Install Export after PDF.
4. Install Print directly if prerequisites are met.
5. Submit when both required outputs are confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r01** confirms Export requires a sequence including PDF installation before Export.
- **dependency-cu10-cu10-r13** shows Print requires runtime, glyph, font, text, and raster, all of which are already in starting_stock.
- **component-installation-dependency-management** emphasizes verifying prerequisites before installation and minimizing redundant calls.

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains: font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready.
2. Check if `pdf_ready` is already present in available_outputs. If not:
   - Install PDF using `install_pdf` (consumes 1 work unit).
   - Confirm `pdf_ready` is in available_outputs.
3. Install Export using `install_export` (consumes 1 work unit).
   - Confirm `export_ready` is in available_outputs.
4. Install Print using `install_print` (consumes 1 work unit).
   - Confirm `print_ready` is in available_outputs.
5. Use `submit_installation` when both `export_ready` and `print_ready` are confirmed in available_outputs.

## Cautions
- Never install components with unmet prerequisites (e.g., installing Export without PDF will void the image).
- Avoid installing unrelated components (e.g., Preview, Screen) which may trigger missing_prerequisite errors.
- Submit only when both required outputs are explicitly ready in available_outputs.
- Verify work_units and remaining_calls to avoid exhausting resources before completing the task.

Current observations and environment feedback always override this skill.