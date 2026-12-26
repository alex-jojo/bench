# Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring print_ready output

## Possible Strategies
Verify print_ready is missing, install Print component using available work units, then submit when all required outputs are ready. Leverage existing components in starting_stock to minimize calls.

## Retrieved Lessons
- From component-installation-dependency-management: Sequential installations require prerequisite validation. Reuse existing outputs to avoid redundant work.
- From dependency-cu04-cu04-r13: Print installation may require sequential dependencies (glyph → font → text → layout → pdf → raster). However, these components are already present in starting_stock.

## Execution Checklist
1. Use `inspect` to confirm print_ready is not in available_outputs
2. Verify all Print prerequisites (glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, raster_ready, runtime_ready) are present in starting_stock
3. Execute `install_print` if work units are available (costs 1 work unit)
4. Confirm print_ready appears in available_outputs
5. Execute `submit_installation` when print_ready is ready (costs 0 work units)

## Cautions
- Verify no hidden prerequisites exist for Print installation beyond those in starting_stock
- Ensure work units are available before installation (current work_units: 11)
- Avoid installing components already present in starting_stock (font, glyph, etc.)
- If installation fails, check for unmet dependencies not explicitly documented in tool descriptions

Current observations and environment feedback always override this skill.