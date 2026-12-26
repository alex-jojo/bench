# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Strategies
- Prioritize direct dependencies (e.g., `room_boundaries` for `floor_slabs`)
- Leverage starting_stock artifacts like `assembled_plan` and `metric_mosaic`
- Validate inventory completeness before `publish` to prevent submission failures

### Sequential Dependency Management
Process in this order: 1. Create wall_network/wall_solids 2. Define wall footprints 3. Cut openings 4. Trace rooms 5. Build floor slabs

### Structural Foundations First
Prioritize wall_network and wall_solids early for stable geometry

### Final Validation
Always verify inventory contains: floor_slabs, walls_with_openings, room_boundaries, and calibrated sheets before publishing

See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed workflows.


## New Section

## Critical Workflow Patterns
- **Calibration First**: Calibrate assembled_plan using stitch_sheets and calibrate_mosaic before structural analysis
- **Wall Preparation Sequence**: extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → extrude_walls
- **Dependency Sequencing**: resolve_door_positions → cut_openings → walls_with_openings; verify wall_solids before processing openings
- **Artifact Reuse**: Leverage starting_stock and completed outputs to avoid redundant operations

## New Section

## Best Practices
1. Validate inventory with `inspect` before each action
2. Sequence operations by dependency: axes → splits → welding → room tracing
3. Reuse preexisting artifacts like assembled_plan and metric_mosaic from starting_stock
4. Minimize tool usage by only employing operations directly contributing to target outputs

## New Section

## Validation Checkpoints
- Confirm `wall_network` exists before extruding walls
- Ensure `door_positions` and `walls_with_openings` are available before final submission
- Verify all required outputs (e.g., `room_boundaries`, `floor_slabs`) are in inventory
- Avoid repeating completed processing or using missing inputs

## File references/workflow-patterns.md

## Example Workflow
1. extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs → extrude_walls
2. calibrate_east_sheet → calibrate_west_sheet → stitch_sheets → calibrate_mosaic
3. resolve_door_positions → cut_openings → walls_with_openings
4. Validate inventory completeness before submission

