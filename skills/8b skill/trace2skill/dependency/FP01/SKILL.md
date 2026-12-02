# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify inventory completeness before submission. Confirm all required outputs (e.g., floor_slabs, wall_solids, walls_with_openings) via `inspect`. Critical workflow: build_floor_slabs must execute before publish; extrude_walls → cut_openings is a mandatory sequence. Check starting_stock and deliverable requirements to identify necessary processing steps in correct order.

### Critical Output Verification
Before using the `publish` tool, confirm all required outputs are in `available_outputs` using `inspect`. Specifically check for `door_positions` (requires `resolve_door_positions` after wall operations) and `floor_slabs` (requires explicit `build_floor_slabs` execution). Verify `walls_with_openings` exists when door openings are required.

### Dependency Tracking
Maintain a mental map of output dependencies: `wall_solids` → `cut_openings` → `walls_with_openings`; `wall_axes` → `split_intersections` → `wall_network`. Use `inspect` after each major operation to validate progress.

### Validation Checklist
- Always inspect inventory using the `inspect` tool before publishing
- Verify all required deliverables (e.g., `walls_with_openings`, `floor_slabs`) are present
- Follow tool dependency chains: `extrude_walls` → `resolve_door_positions` → `cut_openings`
- Confirm `door_positions` is available before cutting openings
- Only use `publish` when available_outputs includes all artifacts in the deliverable's required output chain


## Reference Link
For detailed workflow patterns, see [references/workflow-patterns.md](references/workflow-patterns.md).

## Key Workflow Patterns
- **Fragment Integration First**: Run `stitch_sheets` before spatial analysis to create unified context
- **Wall Network Construction**: Process walls in this order: `extract_wall_axes` → `split_intersections` → `weld_endpoints`
- **Boundary-Driven Outputs**: Derive final deliverables (e.g., `floor_slabs`) directly from `room_boundaries`
- **Assembled Plan First**: Use `assembled_plan` as foundational input for spatial processing
- **Axis Processing Sequence**: Split axes first, then weld endpoints into a network before extruding walls
- **Position Resolution First**: Resolve door positions in model coordinates before cutting openings
- **Dependency Sequencing**: Execute operations in dependency order, ensuring each step's output is available before subsequent tools
- **Single-Use Processing**: Never repeat operations on completed outputs

## Dependency Validation
Before executing any operation, confirm prerequisites are met:
- `wall_network` required for `trace_rooms`
- `wall_solids` required for `cut_openings`
- `metric_mosaic` required for `calibrate_mosaic`
Use `inspect` to validate availability of all dependent outputs.


## Learning objective

## Core Workflow Principles
- **Foundation First**: Begin with wall footprints (`build_wall_footprints`) and extrude walls (`extrude_walls`) to establish structural stability. Calibrate fragments (`calibrate_west_sheet`, `calibrate_east_sheet`) before stitching (`stitch_sheets`).
- **Positional Resolution**: Resolve door positions (`resolve_door_positions`) before cutting openings (`cut_openings`) to ensure alignment.
- **Component Verification**: Confirm inventory contains `floor_slabs`, `walls_with_openings`, `room_boundaries`, and `metric_mosaic` before submission.
- **Dependency Order**: Process incrementally: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `resolve_door_positions`.
- **Avoid Redundancy**: Reuse `assembled_plan` and `wall_network` from starting_stock; never repeat completed operations.

## Processing Order Enforcement
- Always execute `build_wall_footprints` before `extrude_walls`
- Resolve door positions (`resolve_door_positions`) after walls are extruded
- Cut openings only after door positions are resolved
- Use `inspect` after each major operation to confirm outputs

## File references/workflow-patterns.md

## Wall-Door Workflow Pattern
1. Generate wall solids via `extrude_walls`
2. Create wall axes with `extract_wall_axes`
3. Split axes at intersections using `split_intersections`
4. Resolve door positions with `resolve_door_positions` (requires wall solids)
5. Cut openings with `cut_openings`

Always verify `available_outputs` with `inspect` after each step. The `door_positions` output is critical for final publication.

