# Preview and Print Installation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisites for delivering a workstation with Preview and Print ready.

## Possible Strategies
1. Verify starting_stock components (font_ready, glyph_ready, runtime_ready) via inspect.
2. Install Preview component if not already ready.
3. Install Print component if not already ready.
4. Submit when both preview_ready and print_ready are achieved.

## Retrieved Lessons
- **component-installation-prerequisite-management**: Always check for prerequisites before installation to avoid irreversible image voiding.
- **dependency-cu09-cu09-r06**: Validate existing components before new installations to ensure no missing prerequisites.
- **dependency-cu09-cu09-r12**: Preview may require additional dependencies beyond font/glyph, but starting_stock may already satisfy them.

## Execution Checklist
1. **Inspect** available_outputs and remaining_resources to confirm font_ready, glyph_ready, runtime_ready are present and no missing prerequisites for Preview/Print.
2. **Install Preview** using `install_preview` only if preview_ready is not already present.
3. **Install Print** using `install_print` only if print_ready is not already present.
4. **Submit** using `submit_installation` when both preview_ready and print_ready are confirmed in available_outputs.

## Cautions
- Avoid installing components that are already ready to prevent image voiding.
- Ensure work_units are sufficient for installations (current work_units: 11, 2 units needed for Preview and Print).
- Do not assume dependencies beyond what's explicitly stated in starting_stock; use inspect to validate prerequisites for Preview and Print before installation.

Current observations and environment feedback always override this skill.