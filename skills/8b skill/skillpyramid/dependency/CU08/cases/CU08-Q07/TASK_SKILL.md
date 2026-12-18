# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with shared foundational dependencies, ensuring both `export_ready` and `print_ready` outputs are achieved with minimal calls.

## Possible Strategies
1. Install foundational components (runtime, glyph, font, text, layout, raster, pdf) first using sequential-component-installation
2. Parallelize installation of Export and Print components after foundational dependencies are met
3. Verify all required outputs are available before submission

## Retrieved Lessons
- Use sequential-component-installation to install foundational components required by both Export and Print
- Install Export and Print components directly after shared dependencies are fulfilled
- Verify component availability via inspect before proceeding to submission

## Execution Checklist
1. [inspect] Confirm starting_stock has no pre-installed components
2. [install_runtime] Install runtime_ready (required for all components)
3. [install_glyph] Install glyph_ready (required for export/print)
4. [install_font] Install font_ready (required for text rendering)
5. [install_text] Install text_ready (required for layout)
6. [install_layout] Install layout_ready (required for export/print)
7. [install_raster] Install raster_ready (required for image processing)
8. [install_pdf] Install pdf_ready (required for document output)
9. [inspect] Verify all foundational components are in available_outputs
10. [install_export] Install export_ready (target output 1)
11. [install_print] Install print_ready (target output 2)
12. [inspect] Confirm both export_ready AND print_ready are in available_outputs
13. [submit_installation] Submit when all required outputs are ready

## Cautions
- Installing components with missing prerequisites voids the image
- Work units are limited (11 available) - 9 installations required
- Only install components necessary for required_output (export_ready AND print_ready)
- Independent installations may be reordered but must follow dependency chain
- Submission fails if any required output is missing
Current observations and environment feedback always override this skill.