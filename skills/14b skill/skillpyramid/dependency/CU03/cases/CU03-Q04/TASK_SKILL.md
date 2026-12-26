# Print Installation with Runtime Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation with prerequisites for achieving print_ready output

## Possible Strategies
Verify runtime dependencies first, install Print directly since no explicit dependencies are listed, then submit when ready

## Retrieved Lessons
- sequential-component-installation-with-runtime-prerequisites: Highlights need to check runtime dependencies first
- dependency-cu03-cu03-r14: Suggests dependency-ordered installation patterns
- component-installation-prerequisite-sequence: Emphasizes checking for implicit prerequisites

## Execution Checklist
1. Use inspect to confirm available_outputs contains font_ready, glyph_ready, raster_ready, runtime_ready from starting_stock
2. Verify print_ready is not already present in available_outputs
3. Execute install_print to produce print_ready (no explicit prerequisites listed in tool description)
4. Confirm print_ready appears in available_outputs
5. Call submit_installation when print_ready is confirmed

## Cautions
- Ensure no unlisted prerequisites exist for Print installation (inspect for hidden dependencies)
- Avoid over-consumption of work_units (only 11 available)
- Verify submission only occurs when print_ready is explicitly confirmed in available_outputs
- Do not install components unrelated to print_ready (e.g., export, layout) which may introduce untested dependencies

Current observations and environment feedback always override this skill.