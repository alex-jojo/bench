# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Preview components on a workstation with minimal calls while respecting dependencies and submitting only when both required outputs are confirmed.

## Possible Strategies
Install only the missing components needed for required_output (export_ready AND preview_ready), reusing existing starting_stock components (font_ready, glyph_ready, runtime_ready, text_ready). Follow dependency-aware sequencing to avoid irreversible failures.

## Retrieved Lessons
- **Component Installation with Prerequisite Management** (component-installation-prerequisite-management): Ensure dependencies are resolved in sequence and validate prerequisites before installation.
- **Text Installation Dependency** (dependency-cu11-cu11-r20): Confirm that runtime_ready is already present to avoid unnecessary installations.
- **Component Installation Dependency Management** (component-installation-dependency-management): Validate prerequisites using inspect before installation and submit only when required outputs are confirmed.
- **Preview Installation Sequence** (dependency-cu11-cu11-r11): Install runtime, glyph, font, layout, pdf, and screen in sequence before preview_ready.

## Execution Checklist
1. **Inspect** the current image to confirm starting_stock components (font_ready, glyph_ready, runtime_ready, text_ready) are present.
2. **Install layout** if not already present (layout_ready) to satisfy dependencies for Preview.
3. **Install pdf** if not already present (pdf_ready) to satisfy dependencies for Preview.
4. **Install screen** if not already present (screen_ready) to satisfy dependencies for Preview.
5. **Install export** using install_export to achieve export_ready.
6. **Install preview** using install_preview to achieve preview_ready.
7. **Submit** using submit_installation only when both export_ready and preview_ready are confirmed in available_outputs.

## Cautions
- Avoid installing components already present in starting_stock (font, glyph, runtime, text).
- Ensure work_units are sufficient for installation attempts (11 available).
- Never install components with unmet prerequisites (e.g., layout, pdf, screen for Preview).
- Submit only when both required outputs (export_ready AND preview_ready) are explicitly confirmed.

Current observations and environment feedback always override this skill.