# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with preloaded dependencies (font, glyph, layout, raster, runtime, text) using shared dependency management

## Possible Strategies
1. Use shared dependency management to validate prerequisite components
2. Install Export component if not already ready
3. Install Print component if not already ready
4. Submit when both required outputs are ready

## Retrieved Lessons
- Export installation requires validation of prerequisite components beyond font and glyph (dependency-cu03-cu03-r02)
- Print installation requires sequential validation of glyph → font → raster → print (dependency-cu03-cu03-r14)
- Shared dependency management prevents image voiding through proper sequence validation (dependency-cu03-cu03-r17)

## Execution Checklist
1. Inspect available_outputs to confirm starting_stock components are present
2. Install Export component using install_export if export_ready is not present
3. Install Print component using install_print if print_ready is not present
4. Verify both export_ready and print_ready are present in available_outputs
5. Submit using submit_installation when both required outputs are confirmed

## Cautions
- Never install components already present in starting_stock
- Ensure no prerequisite dependencies are missing (already satisfied by starting_stock)
- Submit only when both required outputs are explicitly ready
- With no work units left, installation has no effect

Current observations and environment feedback always override this skill.