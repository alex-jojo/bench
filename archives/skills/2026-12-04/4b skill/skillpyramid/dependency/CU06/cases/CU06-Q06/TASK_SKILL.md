# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components in the correct order, ensuring all prerequisites are met before installation. Submit the workstation once all required outputs are ready.

## Possible Strategies
1. Verify that the prerequisite components (runtime, font, glyph, text, layout, pdf) are already installed or install them if missing.
2. Install Export, Preview, and Print in sequence, ensuring each installation follows the required prerequisites.
3. Submit the workstation once all required outputs (export_ready, preview_ready, print_ready) are confirmed as ready.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensure the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) is completed before installing higher-level components like export_ready and pdf_ready.
- **dependency-cu06-cu06-r12**: Export_ready cannot be installed until the prerequisite installation sequence is fully completed.
- **dependency-cu06-cu06-r18**: Preview_ready and Print_ready require the prerequisite sequence to be valid before installation.

## Execution Checklist
1. **Check available_outputs**: Confirm that text_ready, layout_ready, and pdf_ready are available. If not, install them using `install_text`, `install_layout`, and `install_pdf`.
2. **Install Export**: If `export_ready` is not already available, use `install_export`.
3. **Install Preview**: If `preview_ready` is not already available, use `install_preview`.
4. **Install Print**: If `print_ready` is not already available, use `install_print`.
5. **Submit**: Once all required outputs (export_ready, preview_ready, print_ready) are confirmed as ready, use `submit_installation`.

## Cautions
- Do not install components that are already marked as ready (e.g., `font_ready`, `glyph_ready`).
- Verify that all prerequisites (runtime, font, glyph, text, layout, pdf) are installed in sequence before installing Export, Preview, or Print.
- Limited work units may require prioritizing installations to avoid exceeding the available resources.
- If a component is already ready, skip its installation to avoid voiding the image.
- Always submit the workstation once all required outputs are confirmed as ready.