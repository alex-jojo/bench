# Install Export and Preview with Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components in the correct order, ensuring all prerequisite dependencies are met to achieve `export_ready` and `preview_ready`.

## Possible Strategies
1. **Inspect available outputs** to identify missing components for both `export_ready` and `preview_ready`.
2. **Install prerequisite components** for Preview (Layout, Screen) first, then install Preview.
3. **Install prerequisite components** for Export (Raster, PDF) next, then install Export.
4. **Submit** when both `export_ready` and `preview_ready` are confirmed.

## Retrieved Lessons
- **dependency-cu10-cu10-r11**: Install Preview after Runtime, Glyph, Font, Layout, and Screen.
- **dependency-cu10-cu10-r01**: Install Export after Runtime, Glyph, Font, Text, Raster, and PDF.

## Execution Checklist
1. **[inspect]** Check available_outputs to confirm missing components:
   - For Preview: Layout, Screen are missing.
   - For Export: Raster, PDF are missing.
2. **[install_layout]** Install Layout (prerequisite for Preview).
3. **[install_screen]** Install Screen (prerequisite for Preview).
4. **[install_preview]** Install Preview (now all prerequisites are met).
5. **[install_raster]** Install Raster (prerequisite for Export).
6. **[install_pdf]** Install PDF (prerequisite for Export).
7. **[install_export]** Install Export (now all prerequisites are met).
8. **[submit_installation]** Submit when both `export_ready` and `preview_ready` are present in available_outputs.

## Cautions
- **Install only missing components** to avoid voiding the image.
- **Install in the correct order** to meet dependencies (Layout/Screen before Preview, Raster/PDF before Export).
- **Check work units** to ensure sufficient resources for all installations.
- **Submit only when both outputs are ready** to avoid invalid submissions.
- If any prerequisite is missing, the image is voided and the order ends.