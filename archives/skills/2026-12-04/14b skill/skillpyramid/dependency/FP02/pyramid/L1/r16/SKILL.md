---
name: dependency-fp02-r16
description: |
  Generate Floor Slabs and Walls with Openings for Complete Model Delivery
---

# Generate Floor Slabs and Walls with Openings for Complete Model Delivery

## Purpose
Produce both `floor_slabs` and `walls_with_openings` to satisfy the `complete_model` deliverable by combining independent workflows for floor generation and wall-opening fabrication.

## When to Use
When the `complete_model` deliverable requires both `floor_slabs` and `walls_with_openings` in the confirmed inventory, but the trajectory has not yet included floor slab generation.

## Inputs / Expected Context
- wall_network (from weld_endpoints or similar operations)
- door_positions (from resolve_door_positions or similar operations)
- room_boundaries (from trace_rooms or similar operations)

## Workflow
1. [reuse skill: split-intersections | when: wall_footprints available | provides: split_axes]
2. [reuse skill: weld-endpoints | when: split_axes available | provides: wall_network]
3. [reuse skill: build-wall-footprints | when: room_boundaries available | provides: wall_footprints]
4. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]
5. [reuse skill: build-floor-slabs | when: room_boundaries available | provides: floor_slabs]

## Verification
Confirm both `walls_with_openings` and `floor_slabs` are in the confirmed inventory before attempting `publish`.

## Constraints / Guardrails
- Must execute `build_floor_slabs` independently (not derived from intermediate outputs)
- Cannot reuse wall_solids from prior processing (single-use constraint)
- Requires sufficient work units to complete all operations
- Cannot be applied if room_boundaries or wall_network are missing

## Output
`complete_model` (requires both `floor_slabs` and `walls_with_openings` in confirmed inventory)
