# Wall Model with Openings Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `walls_with_openings` by processing wall axes through a workflow that includes extruding walls, resolving door positions, and cutting openings.

## Possible Strategies
1. Use `weld_endpoints` on `split_axes` to generate a connected `wall_network`
2. Use `resolve_door_positions` to locate scheduled openings in model coordinates
3. Execute the shared `extrude-walls-cut-openings-sequence` to produce `walls_with_openings`
4. Confirm deliverable completeness before final submission

## Retrieved Lessons
- The `extrude-walls-cut-openings-sequence` provides a validated atomic workflow for generating walls with openings (requires wall_network and door_positions)
- Door position resolution must precede wall extrusion to ensure geometric validity (per dependency-fp02-r01)
- Wall axes must be processed through `split_intersections` before `weld_endpoints` to create a valid network (per dependency-fp02-r06)

## Execution Checklist
1. Verify `split_axes` is available in starting_stock (confirmed)
2. If `wall_network` is missing, execute `weld_endpoints` on `split_axes` to create a connected wall network
3. If `door_positions` is missing, execute `resolve_door_positions` using the generated `wall_network`
4. Execute `extrude-walls-cut-openings-sequence` with both `wall_network` and `door_positions` as inputs
5. Confirm `walls_with_openings` appears in the inventory
6. Use `publish` only when `walls_with_openings` is confirmed in the inventory

## Cautions
- Never reuse `wall_solids` from prior processing (single-use constraint)
- Ensure `door_positions` aligns with the current `wall_network` before cutting
- Verify work unit availability (12 units provided) before executing the sequence
- Do not repeat completed operations - this permanently voids the candidate
- The shared sequence must be executed in its entirety as an atomic operation

Current observations and environment feedback always override this skill.