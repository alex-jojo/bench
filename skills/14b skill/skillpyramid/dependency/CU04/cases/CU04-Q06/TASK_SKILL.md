# Install Missing Components for Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install components to achieve export_ready, preview_ready, and print_ready on a workstation where font_ready, glyph_ready, and runtime_ready are already present.

## Possible Strategies
1. **Dependency Chain Following**: Install components in a topological order respecting prerequisites (e.g., runtime → glyph → font → text → layout → pdf → export, and additional steps for print).
2. **Reuse Existing Outputs**: Leverage font_ready, glyph_ready, and runtime_ready from starting_stock to avoid redundant installations.
3. **Sequential Installation**: Install text, layout, pdf, and raster first to satisfy prerequisites for export, preview, and print.

## Retrieved Lessons
- **Component Installation Dependency Management**: Install components in topological order (e.g., runtime → glyph → font → text → layout → pdf → export) to avoid voiding the image. Reuse existing outputs like font_ready and glyph_ready.
- **Print Installation Dependency Chain**: To install print_ready, ensure text, layout, pdf, and raster are installed first, as observed in prior trajectories.
- **Glyph Installation Context**: Install glyph_ready only after runtime_ready is confirmed, which is already satisfied in this case.

## Execution Checklist
1. **Inspect** the current available_outputs to confirm missing components (export, preview, print).
2. **Install text_ready** if not already present (assumed missing from starting_stock).
3. **Install layout_ready** to satisfy dependencies for export and print.
4. **Install pdf_ready** as a prerequisite for export and print.
5. **Install raster_ready** to satisfy print's prerequisites.
6. **Install export_ready** after text, layout, and pdf are ready.
7. **Install preview_ready** after layout and pdf are ready (dependency inferred from context).
8. **Install print_ready** after text, layout, pdf, and raster are ready.
9. **Submit** via submit_installation when all required outputs (export, preview, print) are confirmed in available_outputs.

## Cautions
- **Prerequisite Violations**: Installing a component with unmet prerequisites (e.g., print without raster) will void the image.
- **Redundant Installations**: Avoid reinstalling font_ready, glyph_ready, or runtime_ready, which are already present.
- **Work Unit Efficiency**: Use 7 work units for 7 installations (text, layout, pdf, raster, export, preview, print) to stay within the 11-unit limit.
- **Order Sensitivity**: Reordering components like layout and pdf may risk voiding the image if dependencies are unmet.

Current observations and environment feedback always override this skill.