# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install missing components (Preview and Print) while leveraging existing outputs (Export) to fulfill the required workstation configuration.

## Possible Strategies
1. Verify existing outputs from starting_stock
2. Install Preview directly if no dependencies are required
3. Install Print after ensuring raster_ready is available (based on dependency patterns)
4. Submit when all required outputs are confirmed

## Retrieved Lessons
- From component-installation-dependency-management: 
  - Install components in dependency-compliant order
  - Reuse existing outputs to avoid redundant installations
- From dependency-cu04-cu04-r13: 
  - Print installation requires prior installation of glyph, font, text, layout, pdf, and raster
- From dependency-cu04-cu04-r06: 
  - Avoid installing components that are already ready to prevent image voiding

## Execution Checklist
1. Use `inspect` to confirm current available_outputs and verify export_ready is already present
2. If preview_ready is missing:
   - Install preview_ready using `install_preview`
3. If raster_ready is missing:
   - Install raster_ready using `install_raster`
4. Install print_ready using `install_print`
5. Verify all required outputs (export_ready, preview_ready, print_ready) are present in available_outputs
6. Submit using `submit_installation`

## Cautions
- Never install components that are already ready (e.g., export_ready) to avoid voiding the image
- Verify dependencies for Print installation (specifically raster_ready) before attempting
- Respect work unit constraints (11 available) and remaining calls (13) to avoid resource exhaustion
- If any installation fails due to missing prerequisites, inspect the environment and adjust installation order accordingly

Current observations and environment feedback always override this skill.