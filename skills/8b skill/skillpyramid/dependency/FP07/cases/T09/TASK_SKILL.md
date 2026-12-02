# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model including room floors, walls, and scheduled door openings using sequential processing with wall network preparation.

## Possible Strategies
1. Prepare wall network using fragmented sheets and axes
2. Extrude walls to create full-height solids
3. Resolve door positions in model coordinates
4. Cut openings in wall solids using resolved positions
5. Build floor slabs based on room boundaries
6. Verify all required outputs before final publication

## Retrieved Lessons
- **Wall Network Preparation**: Must execute `stitch_sheets`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints` to create coherent wall network (from dependency-fp07-r16)
- **Floor Slab Dependency**: `build_floor_slabs` requires finalized wall network and room boundaries (from dependency-fp07-r02)
- **Opening Sequence**: `resolve_door_positions` must precede `cut_openings` to generate accurate door placements (from dependency-fp07-r04)
- **Publication Prerequisites**: Final `publish` requires `floor_slabs`, `walls_with_openings`, and `assembled_plan` (from dependency-fp07-r10)

## Execution Checklist
- [ ] **Stitch Sheets**: Execute `stitch_sheets` to register source_sheets into assembled_plan (input: source_sheets)
- [ ] **Extract Wall Axes**: Run `extract_wall_axes` on assembled_plan to get wall_axes
- [ ] **Split Intersections**: Apply `split_intersections` to wall_axes for split_axes
- [ ] **Weld Endpoints**: Use `weld_endpoints` on split_axes to create wall_network
- [ ] **Extrude Walls**: Execute `extrude_walls` on wall_network to generate wall_solids
- [ ] **Resolve Door Positions**: Run `resolve_door_positions` using wall_solids to get door_positions
- [ ] **Cut Openings**: Apply `cut_openings` to wall_solids with door_positions for walls_with_openings
- [ ] **Build Floor Slabs**: Execute `build_floor_slabs` using room_boundaries from wall_network
- [ ] **Verify Inventory**: Confirm floor_slabs, walls_with_openings, and assembled_plan are available
- [ ] **Publish**: Use `publish` to export complete_model when all prerequisites are met

## Cautions
- Cannot repeat completed processing steps (e.g., cannot re-extrude walls)
- Must use available_outputs from starting_stock (east_metric, source_sheets) and intermediate results
- Limited work_units (12) require efficient sequencing - prioritize critical path steps
- If any prerequisite is missing, the final publish will fail
- Wall network preparation is foundational - must complete before floor slabs or openings
- Monitor remaining_calls (14) to avoid exceeding allowed actions

Current observations and environment feedback always override this skill.