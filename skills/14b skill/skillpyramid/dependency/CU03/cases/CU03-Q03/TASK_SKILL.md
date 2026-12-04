# Print Installation with Dependency Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component with validated dependencies to achieve print_ready while preventing image voiding and optimizing resource usage

## Possible Strategies
Follow the dependency chain: glyph → font → raster → print, using prerequisite validation to ensure correct installation sequence and avoid conflicts

## Retrieved Lessons
- Use prerequisite-dependency-management to validate installation order and prevent irreversible image voiding
- Follow the Print Installation Dependency Chain methodology from dependency-cu03-cu03-r14
- Apply Glyph installation validation pattern from dependency-cu03-cu03-r06 to ensure prerequisites are met

## Execution Checklist
1. Inspect available outputs to confirm glyph_ready and runtime_ready are present
2. Validate if font_ready and raster_ready are already available (they are not in this case)
3. Install Font component using install_font (requires 1 work unit)
4. Install Raster component using install_raster (requires 1 work unit)
5. Install Print component using install_print (requires 1 work unit)
6. Verify print_ready is available in available_outputs
7. Submit using submit_installation when all required outputs are confirmed

## Cautions
- Never install components already present in starting_stock (glyph_ready and runtime_ready are already available)
- Ensure work_units are sufficient before installing new components (11 available units is sufficient for this sequence)
- Submit immediately when print_ready is achieved to avoid unnecessary resource expenditure
- With no work units left, installation has no effect - ensure sufficient resources remain for all required installations

Current observations and environment feedback always override this skill.