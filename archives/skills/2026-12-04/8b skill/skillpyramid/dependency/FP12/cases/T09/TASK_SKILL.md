# Generate Complete Architectural Model with Door Openings

## Purpose
Create a fully resolved architectural model including walls, rooms, and door openings through coordinated processing steps. 

## Possible Strategies
1. Extract wall geometry from assembled plan using `split_intersections` → `split_axes` and `weld_endpoints` → `wall_network`
2. Build wall footprints and extrude to solids: `build_wall_footprints` → `extrude_walls` → `wall_solids`
3. Resolve door positions relative to wall solids: [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions]
4. Cut openings in walls using resolved positions: `cut_openings` → `walls_with_openings`
5. Construct floor slabs: `build_floor_slabs` → `floor_slabs`
6. Combine all elements for final publication

## Retrieved Lessons
- Use `split_intersections` and `weld_endpoints` to form coherent wall network (from dependency-fp12-r17)
- Require wall solids before resolving door positions (from dependency-fp12-r19)
- Validate `walls_with_openings` presence before final publication (from dependency-fp12-r17)

## Execution Checklist
- Confirm `assembled_plan` is in available_outputs
- Execute `split_intersections` → produce `split_axes`
- Run `weld_endpoints` → produce `wall_network`
- Perform `build_wall_footprints` → produce `wall_footprints`
- Execute `extrude_walls` → produce `wall_solids`
- [reuse skill: resolve-door-positions | when: wall_solids available]
- Run `cut_openings` → produce `walls_with_openings`
- Execute `build_floor_slabs` → produce `floor_slabs`
- Verify `walls_with_openings` and `floor_slabs` are in available_outputs
- Use `publish` to export complete_model

## Cautions
- Requires valid wall geometry input (network or solids)
- Missing inputs will void the candidate
- Cannot operate on 2D footprints or unconnected axes
- Ensure `walls_with_openings` is available before final publication
- Work units are limited (12 available), prioritize critical operations first
Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: resolve-door-positions | when: the workflow needs resolve-door-positions | provides: Locate door positions in model coordinates based on wall geometry.]