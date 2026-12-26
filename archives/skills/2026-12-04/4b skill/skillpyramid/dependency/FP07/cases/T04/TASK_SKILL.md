# Cut Walls with Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from the wall_network and cutting scheduled openings.

## Possible Strategies
1. Use the existing wall_network to extrude walls into full-height solids (wall_solids)
2. Apply cut_openings to the resulting wall_solids to create walls_with_openings
3. Verify all required outputs are in the confirmed inventory before publishing

## Retrieved Lessons
- Extrude_walls requires wall_network input (available in starting_stock)
- Cut_openings requires wall_solids output (produced by extrude_walls)
- Single-use processing: Each tool may only be executed once
- Prerequisite order: extrude_walls must precede cut_openings

## Execution Checklist
1. [Check] Confirm wall_network is in confirmed inventory
2. Execute: extrude_walls (produces wall_solids)
3. [Check] Confirm wall_solids is in confirmed inventory
4. Execute: cut_openings (produces walls_with_openings)
5. [Check] Confirm walls_with_openings is in confirmed inventory
6. Execute: publish (requires all artifacts)

## Cautions
- Ensure wall_network is available before extrusion
- Do not repeat completed processing steps
- Verify all required outputs are present before publishing
- Single-use processing steps cannot be re-run
- Environmental feedback may override this sequence