# Print Installation with Prerequisites Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with dependency verification for achieving print_ready output.

## Possible Strategies
Verify existing components (glyph, raster, runtime) are ready, then install Print directly since no further dependencies are indicated. Submit once print_ready is achieved.

## Retrieved Lessons
- **component-installation-with-dependency-chain**: Confirmed pattern for verifying prerequisites before installation.
- **dependency-cu01-cu01-r14**: Print installation appears to require no external dependencies beyond its own installation.
- **dependency-cu01-cu01-r15**: Raster and runtime presence verification aligns with starting_stock confirmation.

## Execution Checklist
1. Confirm starting_stock contains glyph_ready, raster_ready, runtime_ready via inspection.
2. Check available_outputs for existing print_ready (if absent, proceed).
3. Execute install_print to produce print_ready.
4. Verify print_ready is in available_outputs.
5. Execute submit_installation to finalize work order.

## Cautions
- Avoid installing redundant components (e.g., font, layout) not required for print_ready.
- Ensure no missing prerequisites for Print (current evidence suggests none required).
- Do not exceed work_units (11 available) or calls (13 remaining).
- Verify starting_stock before installation to prevent unnecessary steps.

Current observations and environment feedback always override this skill.