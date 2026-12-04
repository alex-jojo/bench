---
name: dependency-fp02-r17
description: |
  Provisional Skill: Floor-Plan Model Assembly with Reused Wall-Opening Sequence
---

# Floor-Plan Model Assembly with Reused Wall-Opening Sequence

## Purpose
Deliver a complete floor-plan model with rooms, walls, and door openings by reusing a standardized wall-opening sequence.

## When to Use
When starting_stock includes `assembled_plan`, `door_positions`, and `wall_network`, and the goal is to produce `walls_with_openings`, `floor_slabs`, and `room_boundaries`.

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets` or similar operations)
- `door_positions` (from `resolve_door_positions`)
- `wall_network` (from `weld_endpoints` or similar operations)

## Workflow
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall geometry.  
2. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]  
3. **Trace enclosed rooms** (`trace_rooms`) to define room boundaries.  
4. **Construct floor slabs** (`build_floor_slabs`) based on room boundaries.  
5. **Publish** the final model once all required artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`) are confirmed in inventory.  

## Verification
Confirm `walls_with_openings`, `floor_slabs`, and `room_boundaries` are in the inventory before publishing.

## Constraints / Guardrails
- Cannot reuse prior `wall_solids` (single-use constraint)
- Requires sufficient work units to complete all operations
- Must follow sequence: `build_wall_footprints` → `extrude-walls-cut-openings-sequence` → `trace_rooms` → `build_floor_slabs`

## Output
Final floor-plan model with `walls_with_openings`, `floor_slabs`, and `room_boundaries` confirmed in inventory.
