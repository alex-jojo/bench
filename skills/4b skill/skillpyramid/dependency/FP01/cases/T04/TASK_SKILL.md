# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by cutting scheduled openings in wall_solids, using available wall axes and network definitions.

## Possible Strategies
1. Use existing wall_network from starting stock to extrude walls into wall_solids.
2. Apply cut_openings to walls_solids to create walls_with_openings.
3. Verify that all required inputs (wall_solids, scheduled openings) are present in the inventory.

## Retrieved Lessons
- cut_openings (produces walls_with_openings)
- extrude_walls (requires wall_axes/wall_network)
- wall_network is available in starting_stock
- cut_openings must be called after wall_solids is generated

## Execution Checklist
1. Check if wall_solids is in available_outputs:
   - If present, proceed to cut_openings
   - If missing, call extrude_walls using wall_network
2. Call cut_openings with wall_solids as input
3. Confirm walls_with_openings is in available_outputs
4. Use publish to submit the deliverable when all requirements are met

## Cautions
- Ensure wall_solids is generated before cutting openings
- Avoid reusing completed processing steps
- Verify that scheduled openings are properly defined in the inventory
- Do not skip the extrude_walls step if wall_solids is missing
- Check that wall_network is available in starting_stock before extrusion

Current observations and environment feedback always override this skill.