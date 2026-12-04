# Print Installation with Sequential Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component with validated dependencies and submit when print_ready is achieved, following sequential dependency management.

## Possible Strategies
1. Verify prerequisite components (font, glyph, layout, raster, runtime, text) are already present in starting_stock
2. Install Print component if valid
3. Submit when print_ready is available in available_outputs

## Retrieved Lessons
- print-installation-prerequisite-check: Validates font/glyph/layout/raster/runtime/text prerequisites and uses shared prerequisite validation
- component-installation-prerequisite-management: Ensures sequential dependencies are resolved before installation
- prerequisite-validation-sequential-dependency-management: Standardized process for verifying installation prerequisites and managing dependencies

## Execution Checklist
1. Confirm starting_stock contains font_ready, glyph_ready, layout_ready, raster_ready, runtime_ready, text_ready
2. Inspect available_outputs to verify no redundant installations
3. Install Export component (install_export) if missing (based on historical failures suggesting export_ready may be a prerequisite)
4. Install Print component (install_print) if prerequisites are confirmed
5. Submit when print_ready is explicitly listed in available_outputs

## Cautions
- Installing Print when dependencies are unmet will void the image
- Must verify starting_stock contains font, glyph, layout, raster, runtime, text before installing Print
- Only one work unit is consumed per installation attempt
- Historical failures suggest potential unlisted dependencies (e.g., export_ready) may need verification

Current observations and environment feedback always override this skill.