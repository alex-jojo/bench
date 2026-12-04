# Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where font, glyph, and runtime are already ready, ensuring all prerequisites are met to avoid image voiding.

## Possible Strategies
1. Verify starting_stock contains required base components (font_ready, glyph_ready, runtime_ready)
2. Use prerequisite validation to confirm no missing dependencies for Preview and Print
3. Install Preview component first, then Print component
4. Submit when both required outputs are ready

## Retrieved Lessons
- **prerequisite-validation-sequential-dependency-management**: Always validate prerequisites before installation to prevent irreversible image voiding
- **print-installation-prerequisite-check**: Print may have unresolved dependencies beyond explicitly listed components
- **dependency-cu08-cu08-r11**: Preview installation may require sequential dependencies (runtime → glyph → font → text → screen)

## Execution Checklist
1. **Inspect** current available_outputs to verify starting_stock contains font_ready, glyph_ready, runtime_ready
2. **Install Preview** component using `install_preview` (produces preview_ready)
3. **Install Print** component using `install_print` (produces print_ready)
4. **Submit** using `submit_installation` when both preview_ready and print_ready are in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Verify starting_stock contains all dependencies before installation
- Use `inspect` if dependency status is unclear
- Print may have unlisted dependencies that require additional investigation if installation fails

Current observations and environment feedback always override this skill.