# Export and Preview Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Preview components in the correct sequence to achieve the required outputs, ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. Verify the current state of available outputs and required resources.
2. Install missing prerequisites (layout_ready and pdf_ready) in sequence.
3. Install Export component after completing the prerequisite sequence.
4. Install Preview component after Export is ready.
5. Submit the work order once both components are confirmed as ready.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensures all required components (runtime, glyph, font, text, layout, pdf) are installed in order.
- **dependency-cu06-cu06-r12**: Confirms Preview requires the full prerequisite sequence to be installed.

## Execution Checklist
1. **Inspect current state**:
   - Use `inspect` to confirm available outputs: font_ready, glyph_ready, runtime_ready, text_ready.
   - Verify that layout_ready and pdf_ready are not present (as per starting_stock).

2. **Install missing prerequisites**:
   - If layout_ready is not available, install it using `install_layout`.
   - If pdf_ready is not available, install it using `install_pdf`.

3. **Install Export component**:
   - Use `install_export` to install Export after the prerequisite sequence is complete.

4. **Install Preview component**:
   - Use `install_preview` to install Preview after Export is ready.

5. **Submit the work order**:
   - Use `submit_installation` once both `export_ready` and `preview_ready` are confirmed.

## Cautions
- **Prerequisite sequence**: Ensure all components (runtime, glyph, font, text, layout, pdf) are installed in order. Skipping any step voids the image.
- **Resource constraints**: Use release_candidates and work_units efficiently to minimize calls.
- **Single-use installations**: Do not reinstall components already ready; this voids the image.
- **Order dependency**: Preview cannot be installed without the full prerequisite sequence.
- **Submission**: Only submit when both `export_ready` and `preview_ready` are confirmed.

Current observations and environment feedback always override this skill.