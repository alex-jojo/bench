# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural-model-assembly: Deliver walls with all scheduled openings cut from an assembled plan

## Possible Strategies
Follow the high-level sequence: 
1. Build wall footprints from plan data
2. Extrude walls to create solids
3. Resolve door positions in model coordinates
4. Cut openings into wall solids
5. Confirm deliverable is complete and publish

## Retrieved Lessons
- **dependency-fp04-r02**: Cut openings must occur after resolving door positions and extruding walls. Publication fails without `walls_with_openings`.
- **floor-plan-model-assembly-schema**: Structural path (wall network, room boundaries) and functional path (wall solids, door positions) must be completed separately before final integration.
- **dependency-fp04-r19**: Wall model construction requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence when starting_stock lacks precomputed wall footprints.

## Execution Checklist
1. **Verify starting_stock**: Confirm `assembled_plan` and `source_sheets` are available (as specified in task instruction).
2. **Build wall footprints**: If `wall_footprints` is missing from inventory, execute `build_wall_footprints` (no inputs required).
3. **Generate wall solids**: Execute `extrude_walls` (requires `wall_footprints` from step 2) to produce `wall_solids`.
4. **Resolve door positions**: Execute `resolve_door_positions` (requires `wall_solids` from step 3) to produce `door_positions`.
5. **Cut openings**: Execute `cut_openings` (requires both `wall_solids` from step 3 and `door_positions` from step 4) to produce `walls_with_openings`.
6. **Final verification**: Use `inspect` to confirm `walls_with_openings` is in confirmed inventory.
7. **Publish deliverable**: Execute `publish` only when `walls_with_openings` is confirmed.

## Cautions
- **Order dependency**: Repeating `extrude_walls` or `cut_openings` after completion will void the work order.
- **Inventory checks**: Never assume `wall_footprints` or `door_positions` are precomputed; verify with `inspect` before proceeding.
- **Resource constraints**: With only 12 work_units available, avoid redundant operations like `build_floor_slabs` unless explicitly required by the deliverable.
- **Submission requirement**: `publish` must be called only when `walls_with_openings` is confirmed in inventory; premature submission will fail.

Current observations and environment feedback always override this skill.