# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always call critical tools producing target outputs first. Verify all required outputs in available_outputs before publishing. Follow this checklist: 1. Inspect inventory for required outputs 2. Prioritize tool calls for target deliverables 3. Confirm all dependencies are present before publishing

## Workflow Patterns
[workflow-patterns.md](workflow-patterns.md): Detailed sequence for architectural processing

## Calibration as Foundation
Calibrate the mosaic first (using `calibrate_mosaic`) to establish a common reference frame. This ensures accurate measurements for all subsequent geometric operations.

## Axis Processing Order
Process wall axes in sequence: extract_wall_axes → split_intersections → weld_endpoints to form the wall network.

## Key Principles
1. Reuse available outputs from starting stock to avoid redundant processing.
2. Follow the correct sequence of tools to ensure intermediate outputs are available.
3. Use the tool explicitly designed to produce the requested deliverable as the final step.

## Workflow Sequence
build_wall_footprints → extrude_walls → cut_openings → trace_rooms → build_floor_slabs

## Reuse Strategy
Always check available_outputs first before requesting new processing

## Publication Check
Only publish when all required artifacts (floor_slabs, walls_with_openings, room_boundaries, assembled_plan) are confirmed in inventory


## File workflow-patterns.md

---
name: workflow-patterns
description: Architectural processing sequence
---

# Workflow Patterns

## Logical Processing Order
1. `build_wall_footprints` (requires `wall_axes`)
2. `extrude_walls` (requires `wall_solids`)
3. `cut_openings` (requires `walls_with_openings`)
4. `resolve_door_positions` (requires `door_positions`)
5. `trace_rooms` (requires `room_boundaries`)
6. `build_floor_slabs` (requires `floor_slabs`)

## Dependency Check
Always verify required inputs from starting_stock before processing

