# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with room floors and walls, including all scheduled door openings, using an existing assembled plan.

## Possible Strategies
1. Construct floor slabs from plan data using `build_floor_slabs`
2. Extrude wall footprints into 3D solids with `extrude_walls`
3. Resolve door positions in model coordinates via `resolve_door_positions`
4. Cut openings in wall solids using `cut_openings`
5. Verify all required components are in inventory before final submission

## Retrieved Lessons
- **Floor Slabs Requirement**: `build_floor_slabs` must precede `publish` (dependency-fp12-r04)
- **Wall Construction Hierarchy**: `build_wall_footprints` → `extrude_walls` → `cut_openings` is critical (dependency-fp12-r20)
- **Door Position Dependency**: `resolve_door_positions` must precede `cut_openings` (dependency-fp12-r07)
- **Publication Requirements**: `complete_model` needs `floor_slabs`, `walls_with_openings`, `door_positions`, and `metric_mosaic` (dependency-fp12-r10)

## Execution Checklist
1. **Build Floor Slabs** - Use `build_floor_slabs` to create floor_slabs (required for publication)
2. **Extrude Walls** - Execute `extrude_walls` to generate wall_solids from wall footprints
3. **Resolve Door Positions** - Run `resolve_door_positions` to determine opening locations
4. **Cut Openings** - Apply `cut_openings` to create walls_with_openings using door_positions
5. **Inspect Inventory** - Use `inspect` to confirm all required outputs are present
6. **Publish Model** - Execute `publish` only when floor_slabs, walls_with_openings, door_positions, and metric_mosaic are confirmed

## Cautions
- Limited work units (12) require efficient processing sequence
- Cannot repeat completed operations or use missing inputs
- Verify all required outputs are present before submission
- Starting stock includes assembled_plan but may lack critical components like wall_solids
- Work order requires 14 calls - prioritize essential operations first

Current observations and environment feedback always override this skill.