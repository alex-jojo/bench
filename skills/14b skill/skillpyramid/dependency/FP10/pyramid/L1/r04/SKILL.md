---
name: dependency-fp10-r04
description: |
  Provisional Skill for Floor-Plan Model Completion
---

# Provisional Skill for Floor-Plan Model Completion

## Purpose
Deliver the `complete_model` by ensuring both `floor_slabs` and `walls_with_openings` are present in the confirmed inventory before final submission.

## When to Use
When preparing to publish the floor-plan model, ensuring all prerequisites for `complete_model` are fulfilled.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: generating room boundaries and door positions | provides: wall_network and door_positions]
2. **Trace rooms** (`trace_rooms`) to identify enclosed spaces and their boundaries.
3. **Extrude walls** (`extrude_walls`) to generate full-height wall solids.
4. **Cut openings** (`cut_openings`) to finalize wall geometries with door/window placements.
5. **Build floor slabs** (`build_floor_slabs`) to complete the structural base.
6. **Publish** (`publish`) the model only when both `floor_slabs` and `walls_with_openings` are confirmed in inventory.

## Verification
Confirm presence of `floor_slabs` and `walls_with_openings` in the confirmed inventory before executing `publish`.

## Constraints / Guardrails
- `build_floor_slabs` must execute after `cut_openings` to ensure all prerequisites (e.g., `room_boundaries`) are available.
- Repeating `build_floor_slabs` voids the candidate; execute it once and only once.
- `publish` fails if either `floor_slabs` or `walls_with_openings` is missing.

## Output
- `complete_model` (published floor-plan model with all structural elements)
