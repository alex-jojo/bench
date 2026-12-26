# Print Ready Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component (print_ready) in the correct order while respecting resource constraints and dependency requirements.

## Possible Strategies
1. Inspect the current state to identify missing components.
2. Install missing prerequisites in the required sequence (font, text, layout, pdf).
3. Install the Print component after all prerequisites are ready.
4. Submit the installation when all required outputs are ready.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensure components are installed in the correct order (runtime, glyph, font, text, layout, pdf).
- **dependency-cu06-cu06-r14**: Print requires layout_ready to be installed first.

## Execution Checklist
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Install font_ready** if not already present.
3. **Install text_ready** if not already present.
4. **Install layout_ready** if not already present.
5. **Install pdf_ready** if not already present.
6. **Install print_ready** after layout_ready and pdf_ready are installed.
7. **Submit** the installation when all required outputs (print_ready) are ready.

## Cautions
- Installing components that are already ready voids the image. Ensure all prerequisites are installed before attempting to install Print.
- Only one release candidate is available. Install components in the correct sequence to avoid exceeding resource limits.
- If any prerequisite is missing, the installation of Print will fail. Always verify prerequisites before proceeding.