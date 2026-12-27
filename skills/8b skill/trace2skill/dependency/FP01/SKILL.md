# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Validation Checkpoints
- Always verify required_outputs against deliverable specifications
- Confirm all components (e.g., floor_slabs, walls_with_openings) are present in inventory before using `publish`
- Follow explicit processing order requirements from required_output field

## Critical Workflow Steps
1. Execute wall processing sequence: trace_rooms → extrude_walls → cut_openings → resolve_door_positions → build_floor_slabs
2. Verify inventory completeness via `inspect` before final submission
3. Ensure calibration chain (calibrate_east_sheet → stitch_sheets → calibrate_mosaic) is complete

## Core Workflows
1. **Fragment Calibration**: Run `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` to create `assembled_plan` (validate `east_metric`/`west_metric` exist first)
2. **Wall Network**: Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` for `wall_network` (confirm `split_axes` completes before welding)
3. **Door Resolution**: Use `resolve_door_positions` with `wall_network` then `cut_openings` to produce `walls_with_openings`
4. **Room Definition**: Trace rooms via `trace_rooms` → `build_floor_slabs` using `room_boundaries`

## Dependency Validation
- Verify initial inventory contains `assembled_plan`, `east_metric`, `west_metric`, and `source_sheets`
- Confirm `split_axes` completes before `weld_endpoints`
- Ensure `door_positions` exist before `cut_openings`
- Inspect inventory after each major operation
- Publish only when all deliverables (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `wall_network`) are confirmed

**Consequence of failure**: Premature submission voids candidate and ends order

- [wall-processing-workflow](references/wall-processing-workflow.md)

- [workflow-patterns](references/workflow-patterns.md)


## File references/wall-processing-workflow.md

## Wall Processing Workflow
1. Extract wall axes (extract_wall_axes)
2. Split axes at intersections (split_intersections)
3. Weld endpoints into network (weld_endpoints)
4. Trace room boundaries (trace_rooms)
5. Extrude walls to full height (extrude_walls)
6. Resolve door positions (resolve_door_positions)
7. Cut openings in walls (cut_openings)
8. Build final floor slabs (build_floor_slabs)

This sequence ensures all prerequisites for floor_slabs are met before submission.

## File references/workflow-patterns.md

## Workflow Patterns
1. **Calibration Chain**: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets`
2. **Wall Construction**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `build_floor_slabs`
3. **Resource Management**: Track work units (1 per operation, 0 for publish) and calls. Never repeat completed processing.
4. **Pre-Publish Validation**: Check inventory contains walls_with_openings, door_positions, and wall_solids. Confirm floor_slabs exist for 'room floors and walls' deliverables.

