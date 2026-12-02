# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core Principles
- **Prerequisite Verification**: Confirm prerequisite outputs (e.g., `wall_axes` for `split_intersections`) exist in inventory before executing dependent operations.
- **Topological Workflow Order**: Execute in this sequence: `weld_endpoints` → `resolve_door_positions` → `trace_rooms` → `build_floor_slabs` → `cut_openings`. Validate each step's output before proceeding.
- **Starting Stock Leverage**: Reuse pre-existing artifacts like `assembled_plan` or `split_axes` to avoid redundant processing. Check `available_outputs` before initiating new steps.
- **Submission Validation**: Confirm all required deliverables (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are present in inventory before calling `publish`.

## Critical Workflow Checks
1. **Output Alignment**: Verify produced outputs match deliverables (e.g., `cut_openings` for `walls_with_openings`).
2. **Processing Sequence**: Follow: `build_wall_footprints` → `extrude_walls` → `cut_openings` → `resolve_door_positions`. Avoid non-essential steps like `build_floor_slabs` unless required.
3. **Dependency Validation**: Confirm `wall_solids` exists before dependent tools.

- [Workflow patterns](references/workflow-patterns.md) for structured processing sequences

## Required Outputs and Workflow
Before publishing, confirm inventory contains:
- floor_slabs
- wall_solids
- walls_with_openings
- door_positions
- room_boundaries
- wall_network

Follow this sequence:
1. Extract wall axes (`extract_wall_axes`)
2. Split axes (`split_intersections`)
3. Weld endpoints (`weld_endpoints`)
4. Extrude walls (`extrude_walls`)
5. Cut openings (`cut_openings`)
6. Trace rooms (`trace_rooms`)
7. Inspect final inventory (`inspect`)

## Calibration Sequence
Calibrate fragments first using `calibrate_east_sheet` and `calibrate_west_sheet` to establish shared coordinates. Stitch sheets with `stitch_sheets` after alignment.

## Wall Network Construction
Process walls in this order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` to create a robust network. Use `trace_rooms` early to define room boundaries aligned with wall axes.

## Validation Checkpoints
- Inspect inventory with `inspect` after each major step
- Confirm `walls_with_openings` and `floor_slabs` exist before publishing
- Only use outputs directly contributing to the target deliverable
- Verify all required artifacts are present in inventory before finalizing with `publish`


## File references/workflow-patterns.md

## Topological Processing Patterns

1. **Wall Network Foundation**: `weld_endpoints` → `split_intersections` → `trace_rooms`
2. **Structural Build Order**: `build_wall_footprints` → `extrude_walls` → `cut_openings`
3. **Calibration Sequence**: `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets`

## Artifact Reuse Guidelines

- Always check starting_stock before processing
- Reuse validated outputs like `assembled_plan` and `split_axes`
- Avoid recalculating metrics when `metric_mosaic` is available

