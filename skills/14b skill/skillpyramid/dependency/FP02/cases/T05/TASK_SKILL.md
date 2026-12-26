# Wall Opening Fabrication (Shared Atomic Core)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings for deliverables requiring wall openings by executing extrude_walls → resolve_door_positions → cut_openings, ensuring all dependencies are met.

## Possible Strategies
1. Verify wall_network is available (via weld_endpoints on wall_axes if missing)
2. Build wall_footprints from wall_network
3. Extrude walls to create wall_solids
4. Resolve door positions using assembled_plan
5. Cut openings in wall_solids to produce walls_with_openings
6. Confirm all required outputs are in inventory before publishing

## Retrieved Lessons
- **generate-walls-with-openings**: Demonstrates the core sequence of wall_solids + door_positions → walls_with_openings
- **dependency-fp02-r06**: Highlights that wall_network (from weld_endpoints) is required for build_wall_footprints
- **dependency-fp02-r17**: Emphasizes verification of starting_stock elements like assembled_plan and wall_axes
- **dependency-fp02-r12**: Confirms extrude_walls must precede cut_openings and resolve_door_positions must occur before cutting

## Execution Checklist
1. **Verify wall_network availability**:
   - If missing, execute `weld_endpoints` on `wall_axes` (from starting_stock)
2. **Build wall footprints**:
   - Run `build_wall_footprints` (requires `wall_network`)
3. **Extrude walls**:
   - Execute `extrude_walls` (requires `wall_footprints`) to generate `wall_solids`
4. **Resolve door positions**:
   - Run `resolve_door_positions` using `assembled_plan` (from starting_stock) to get `door_positions`
5. **Cut openings**:
   - Execute `cut_openings` with `wall_solids` and `door_positions` as inputs
6. **Confirm deliverable**:
   - Use `inspect` to verify `walls_with_openings` is in confirmed inventory
7. **Publish**:
   - Only when `walls_with_openings` is confirmed and all required resources are available

## Cautions
- **Avoid reprocessing**: Use `inspect` to confirm operations like `weld_endpoints` or `extrude_walls` haven't already been executed
- **Order dependency**: `resolve_door_positions` must precede `cut_openings` (door coordinates required for cutting)
- **Inventory validation**: `publish` fails if `walls_with_openings` is missing or if any required resource (e.g., `metric_mosaic`) is unconfirmed
- **Single-use operations**: Repeating `cut_openings` or `extrude_walls` voids the candidate

Current observations and environment feedback always override this skill.