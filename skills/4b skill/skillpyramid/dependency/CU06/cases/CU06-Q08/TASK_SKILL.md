# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components in the correct order, ensuring all prerequisites are met and resources are used efficiently.

## Possible Strategies
1. Verify if export_ready and print_ready are already available.
2. Install required prerequisites (e.g., pdf_ready) if missing.
3. Install Export and Print components in dependency order.
4. Submit installation when all required outputs are ready.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensure components are installed in the correct order (runtime, glyph, font, text, layout, pdf).
- **dependency-cu06-cu06-r02**: Check prerequisites before installing export_ready.
- **dependency-cu06-cu06-r14**: Verify that print_ready requires layout_ready.

## Execution Checklist
1. **Inspect** the current state to check if export_ready and print_ready are already available.
2. **Install** the missing prerequisite components in sequence:
   - Install pdf_ready if not already present.
3. **Install** export_ready after confirming all prerequisites are met.
4. **Install** print_ready after confirming layout_ready is present.
5. **Submit** the installation when both export_ready and print_ready are ready.

## Cautions
- Installing a component with missing prerequisites voids the image.
- Resource constraints (work_units) must be respected.
- Submit only when all required outputs are ready.
- Only one release_candidate is available, so prioritize installing one component at a time.