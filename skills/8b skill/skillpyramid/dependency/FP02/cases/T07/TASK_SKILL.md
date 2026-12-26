# Wall Openings Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Standardize the creation of walls with openings through a validated sequence of operations to achieve the required deliverable `walls_with_openings`.

## Possible Strategies
1. Construct wall footprints using `build_wall_footprints`
2. Extrude footprints to create full-height wall solids with `extrude_walls`
3. Resolve door positions using `resolve_door_positions` with `assembled_plan` coordinates
4. Cut openings from wall solids with `cut_openings` to produce `walls_with_openings`
5. Verify inventory completeness before publication

## Retrieved Lessons
- **Mandatory Sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from wall-openings-preparation)
- **Dependency Requirements**: `assembled_plan` is required for door position resolution (from dependency-fp02-r04)
- **Publication Constraints**: `walls_with_openings` must be confirmed in `available_outputs` before using `publish` (from wall-openings-preparation)

## Execution Checklist
- Confirm `assembled_plan` is in inventory (starting stock includes this)
- Execute `build_wall_footprints` to create wall footprints
- Run `extrude_walls` to generate wall solids from footprints
- Use `resolve_door_positions` to determine opening locations
- Apply `cut_openings` to walls_with_openings using door_positions
- Inspect inventory with `inspect` to verify `walls_with_openings` is present
- Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`

## Cautions
- Requires sequential execution of all four core operations
- `build_floor_slabs` is not required for this specific deliverable (target is `walls_with_openings`)
- Work units must be sufficient for all operations (12 units available)
- Cannot repeat completed processing steps
- Submission requires confirmed inventory of `walls_with_openings`

Current observations and environment feedback always override this skill.