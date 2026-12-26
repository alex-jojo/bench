# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Requirements
1. **Validate inventory completeness**: Before using `publish`, cross-check `available_outputs` against required outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`).
2. **Trace dependencies backward**: Infer necessary tools (e.g., `build_floor_slabs` for `floor_slabs`, `resolve_door_positions` for `door_positions`) even if not in starting_stock.
3. **Pre-submission checklist**: Use `inspect` to verify resources and ensure all mandatory outputs are present.

## Core Workflow Principles
1. **Dependency prioritization**: Process wall axes → wall network → footprints → rooms before core operations. Follow output dependencies strictly (e.g., `walls_with_openings` requires `door_positions`).
2. **Direct output focus**: After infrastructure (walls/rooms), immediately generate target deliverables like `floor_slabs`.
3. **Validation check**: Confirm all inputs are in inventory before critical operations.

## Key Workflows
1. **Assemble fragments first**: Use `stitch_sheets` to register east/west fragments before extracting axes or tracing rooms.
2. **Sequential wall network**: Process `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions` in order.
3. **Room-driven output**: Trace rooms before building floor slabs to ensure spatial alignment.

## Validation Checklist
- Ensure `wall_solids` exists before `cut_openings`
- Verify `door_positions` align with `walls_with_openings`
- Confirm `metric_mosaic` or calibrated sheets are available for final operations
- Always inspect inventory before publishing

## Prerequisite Order
1. Structural foundation: `build_wall_footprints` → `extrude_walls` → `cut_openings`
2. Room analysis: `trace_rooms` → `build_floor_slabs`
3. Metric calibration: `calibrate_east_sheet`/`calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`
4. Final validation: `inspect` → `publish`


For detailed workflow sequences, see [Workflow Patterns](references/workflow-patterns.md) and [Dependency Patterns](references/dependency-patterns.md).## References

For detailed workflow sequences, see [references/workflow-patterns.md](#workflow-patterns) and [references/dependency-patterns.md](#dependency-patterns).

## File references/dependency-patterns.md

## Wall Infrastructure Sequence
1. Extract wall axes (`extract_wall_axes`) → split intersections (`split_intersections`) → weld endpoints (`weld_endpoints`) → build wall footprints (`build_wall_footprints`) → extrude walls (`extrude_walls`).
2. Resolve door positions (`resolve_door_positions`) → cut openings (`cut_openings`) → generate `walls_with_openings`.

### Deliverable Optimization
After foundational elements are complete, directly execute operations that produce the requested output (e.g., `build_floor_slabs` after rooms are defined).

## File references/workflow-patterns.md

---
# Workflow Patterns

## Required Sequence
1. Build foundational elements (`build_wall_footprints`, `extrude_walls`)
2. Process openings (`cut_openings`, `resolve_door_positions`)
3. Final validation (`inspect`, `publish`)

## Dependency Table
| Output | Required Inputs |
|--------|----------------|
| walls_with_openings | wall_solids |
| metric_mosaic | east_metric, west_metric |

---

