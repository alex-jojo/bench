# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments, wall axes, and existing architectural data.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system
2. Stitch fragments into a unified plan for comprehensive analysis
3. Extract wall axes to define structural boundaries
4. Apply door position resolution using existing wall data

## Retrieved Lessons
- **Dependency-fp01-r16**: Use the wall_modification skill to coordinate door positioning with wall adjustments and opening resolution
- **Dependency-fp01-r12**: Follow sequential processing (stitching → axis extraction → door resolution) to ensure inventory completeness
- **Dependency-fp01-r10**: Delegating wall modification tasks ensures consistency with core architectural workflows

## Execution Checklist
1. [Calibrate east_sheet] to establish east_fragment coordinates
2. [Calibrate west_sheet] to establish west_fragment coordinates
3. [Stitch sheets] to register fragments in a common frame
4. [Extract wall axes] to define structural alignment across the plan
5. [Resolve door positions] to locate openings in model coordinates
6. [Inspect] to verify door_positions is in available_outputs
7. [Publish] when all artifacts (door_positions, wall_axes, stitched_plan) are confirmed

## Cautions
- Ensure calibrate_east_sheet and calibrate_west_sheet are completed before stitching
- Do not repeat calibrate_mosaic unless explicitly required by the inventory
- Verify that wall_axes is present before resolving door positions
- If door_positions is missing, recheck that all prerequisite steps (stitching, axis extraction) were completed
- Always use inspect before publish to confirm inventory completeness