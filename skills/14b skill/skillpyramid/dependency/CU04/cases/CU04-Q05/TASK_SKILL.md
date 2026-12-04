# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation with font, glyph, and runtime already available, using minimal calls and ensuring all dependencies are met.

## Possible Strategies
1. Use the shared dependency-chain-installation-process to validate and install any missing prerequisites for Preview and Print.
2. Install Preview and Print components in sequence after confirming their prerequisites are satisfied.
3. Submit the work image only when both preview_ready and print_ready are explicitly available.

## Retrieved Lessons
- **dependency-cu04-cu04-r13**: Print installation requires sequential validation of dependencies like glyph, font, text, layout, pdf, and raster.
- **dependency-cu04-cu04-r12**: Preview may require layout_ready or other components beyond font, glyph, and runtime.
- **dependency-chain-installation-process**: Always validate prerequisites before installing components to avoid voiding the image.

## Execution Checklist
1. **Inspect** the current available_outputs and remaining resources to confirm font_ready, glyph_ready, and runtime_ready are present.
2. **Identify missing dependencies** for Preview and Print using the shared dependency-chain-installation-process. For example:
   - Preview may require layout_ready or text_ready.
   - Print may require raster_ready, export_ready, or pdf_ready.
3. **Install missing dependencies** using the shared process (e.g., install_layout, install_raster, install_pdf).
4. **Install Preview** using `install_preview` after confirming all prerequisites are satisfied.
5. **Install Print** using `install_print` after confirming all prerequisites are satisfied.
6. **Submit** via `submit_installation` only when both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Never install Preview or Print without first validating their prerequisites using the shared dependency process.
- Avoid redundant installations by reusing completed outputs (e.g., font_ready, glyph_ready).
- Submit only when both required outputs (preview_ready and print_ready) are explicitly available.
- If any prerequisite is missing during installation, the image will be voided, so ensure all dependencies are resolved before proceeding.

Current observations and environment feedback always override this skill.