# Print Component Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for achieving print_ready output in a workstation configuration

## Possible Strategies
Direct installation of Print component is valid when raster_ready and runtime_ready are already present in starting_stock, based on dependency patterns from prior successful installations

## Retrieved Lessons
- From dependency-cu12-cu12-r13: Confirmed that Print installation sequence requires runtime → glyph → font → text → raster → print
- From dependency-cu12-cu12-r14: Confirmed that Raster is a prerequisite for Print installation
- From dependency-cu12-cu12-r16: Validated that Raster installation requires glyph, font, text, and layout components

## Execution Checklist
1. Confirm through inspect that raster_ready and runtime_ready are present in available_outputs (already satisfied by starting_stock)
2. Execute install_print to produce print_ready output
3. Verify print_ready is in available_outputs
4. Call submit_installation when print_ready is achieved

## Cautions
- While current evidence shows raster_ready and runtime_ready are sufficient, there may be hidden dependencies not documented in tool descriptions
- Avoid installing Print before raster_ready is achieved (as shown in dependency-cu12-cu12-r14 failure case)
- Ensure no work units are exhausted during installation (current resources show 11 work units available)

Current observations and environment feedback always override this skill.