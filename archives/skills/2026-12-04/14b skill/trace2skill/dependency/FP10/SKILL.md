# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Verification Checkpoints
Before publishing, confirm:
1. All required outputs (e.g., `walls_with_openings`, `room_boundaries`) are in `available_outputs`
2. Dependencies like `door_positions` and `wall_solids` are resolved
3. Foundations (`floor_slabs`, `wall_footprints`) precede structural elements
4. Use `inspect` to validate inventory completeness

See [references/verification-checklist.md](references/verification-checklist.md) for detailed validation steps.


## Inventory Reuse
Always check starting_stock and available_outputs first. Reuse pre-existing artifacts like `assembled_plan`, `split_axes`, and `door_positions` to avoid redundant processing and conserve work units.


## Structural Processing Sequence
Follow this order: `trace_rooms` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_floor_slabs` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. Ensure `split_axes` precedes `weld_endpoints` and `trace_rooms` establishes spatial relationships before wall construction.


## Prioritize Calibration
Always calibrate the assembled plan first using `calibrate_mosaic` to establish a consistent coordinate system before extracting geometric features.


## File references/verification-checklist.md

---
name: verification-checklist
description: Steps to validate output completeness before submission
---

# Verification Checklist

## Pre-Publication Validation
1. Use `inspect` to list available_outputs
2. Cross-reference with deliverable requirements
3. Confirm all required artifacts are present in inventory
4. Verify dependencies are satisfied (e.g., `door_positions` requires `resolve_door_positions`)

## Dependency Mapping Example
| Deliverable       | Required Tool               |
|-------------------|-----------------------------|
| door_positions    | resolve_door_positions      |
| metric_mosaic     | calibrate_mosaic            |
| wall_network      | weld_endpoints              |
| walls_with_openings | extrude_walls → cut_openings |
| floor_slabs       | build_floor_slabs           |

## Processing Order Guidelines
1. `trace_rooms` establishes spatial relationships before wall construction
2. `split_axes` must precede `weld_endpoints`
3. `wall_solids` is required before `cut_openings`
4. Foundations (`floor_slabs`, `wall_footprints`) must be complete before structural elements

