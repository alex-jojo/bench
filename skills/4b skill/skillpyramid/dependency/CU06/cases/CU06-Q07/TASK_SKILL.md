# Install Export and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct order after ensuring all prerequisite components are installed to meet the required outputs.

## Possible Strategies
1. Inspect the current state to confirm no components are ready.
2. Install the prerequisite components in sequence: runtime, glyph, font, text, layout, pdf.
3. Install the Export component.
4. Install the Print component.
5. Submit the installation once both components are ready.

## Retrieved Lessons
- **dependency-cu06-cu06-r02**: Ensure the prerequisite sequence (runtime, glyph, font, text, layout, pdf) is completed before installing Export.
- **dependency-cu06-cu06-r14**: Install Layout before Print to satisfy its prerequisite.

## Execution Checklist
1. **Inspect** the current state to confirm no components are ready.
2. **Install runtime** (required for all components).
3. **Install glyph** (part of the prerequisite sequence).
4. **Install font** (part of the prerequisite sequence).
5. **Install text** (part of the prerequisite sequence).
6. **Install layout** (required for Print and part of the prerequisite sequence).
7. **Install pdf** (part of the prerequisite sequence).
8. **Install export** (after completing the prerequisite sequence).
9. **Install print** (after Layout is installed).
10. **Submit installation** when both export_ready and print_ready are confirmed.

## Cautions
- **Prerequisite sequence**: Missing any component in the sequence will void the image and end the order.
- **Single-use installations**: Reinstalling already ready components is invalid.
- **Work units**: Ensure sufficient work units are available for all installations.
- **Order**: Follow the exact sequence to avoid voiding the image.