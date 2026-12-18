# Install Export, Preview, and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components in the correct dependency order to fulfill the workstation requirements with minimal work unit usage.

## Possible Strategies
1. Verify starting_stock contains required components
2. Install Preview first (no prerequisites missing)
3. Install Print after Preview is ready
4. Submit installation when all required outputs are complete

## Retrieved Lessons
- **Print Installation Requires Preview**: From dependency-cu12-cu12-r14, print_ready depends on preview_ready
- **Glyph Reuse**: From dependency-cu12-cu12-r08, glyph_ready is already available in starting_stock
- **Prerequisite Validation**: From dependency-cu12-cu12-r07, installing components in sequence avoids image voiding

## Execution Checklist
1. **Initial Inspection**: Use `inspect` to confirm `export_ready` is available (already present in starting_stock)
2. **Install Preview**: Execute `install_preview` to produce `preview_ready` (no prerequisites missing)
3. **Install Print**: Execute `install_print` to produce `print_ready` (requires `preview_ready` from previous step)
4. **Final Submission**: Use `submit_installation` when all required outputs (`export_ready`, `preview_ready`, `print_ready`) are in `available_outputs`

## Cautions
- **Work Unit Limit**: Only 11 work units available - avoid unnecessary installations
- **Prerequisite Order**: Installing Print before Preview would void the image
- **No Reuse**: Cannot reuse components already in starting_stock (e.g., export_ready)
- **Single-Use Constraint**: Any installation attempt with missing prerequisites permanently voids the image

Current observations and environment feedback always override this skill.