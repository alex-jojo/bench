# Install Export with Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component only after all required prerequisites (layout_ready, pdf_ready) are met, ensuring valid installation and minimal calls.

## Possible Strategies
1. Inspect available outputs to verify prerequisites.
2. Install missing prerequisites (layout, pdf) in sequence.
3. Install Export after prerequisites are confirmed.
4. Submit installation once all outputs are ready.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensures components are installed in the correct order (runtime, glyph, font, text, layout, pdf).
- **dependency-cu06-cu06-r02**: Validates prerequisite sequence before installing Export.

## Execution Checklist
1. **Inspect** the current available outputs to check if `layout_ready` and `pdf_ready` are present.
   - If both are present, proceed to install Export.
   - If either is missing, install the missing prerequisite(s) first.
2. **Install** `layout` if not already ready:
   - Command: `install_layout`
   - Produces: `layout_ready`
3. **Install** `pdf` if not already ready:
   - Command: `install_pdf`
   - Produces: `pdf_ready`
4. **Install** `export` after confirming `layout_ready` and `pdf_ready`:
   - Command: `install_export`
   - Produces: `export_ready`
5. **Submit** the installation once `export_ready` is confirmed:
   - Command: `submit_installation`

## Cautions
- Missing prerequisites (e.g., layout or pdf) cause permanent image voiding. Always verify prerequisites before installation.
- Install only required components to minimize calls and work units.
- Do not reinstall already ready components, as it voids the image.
- Submit immediately when all requested outputs (`export_ready`) are confirmed.