---
name: dependency-fp02-r15
description: |
  Provisional Skill: Build Floor Slabs for Enclosed Rooms
---

# Build Floor Slabs for Enclosed Rooms

## Purpose
Execute the core workflow of generating floor slabs for enclosed rooms by reusing the extrude-walls-cut-openings-sequence atomic operation.

## When to Use
When the required output is floor_slabs and the inventory contains wall_network and room_boundaries, but walls_with_openings are not yet available.

## Inputs / Expected Context
- wall_network (from weld_endpoints or similar operations)
- room_boundaries (from trace_rooms or similar operations)

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network available | provides: walls_with_openings]
2. [reuse skill: build_floor_slabs | when: walls_with_openings and room_boundaries available | provides: floor_slabs]

## Verification
Confirm floor_slabs is in the inventory after executing both steps in sequence.

## Constraints / Guardrails
- Must execute extrude-walls-cut-openings-sequence before build_floor_slabs
- Cannot reuse walls_with_openings from prior processing (single-use constraint)
- Requires sufficient work units to complete both operations
- Cannot be applied if wall_network or room_boundaries are missing

## Output
floor_slabs (floor slabs for enclosed rooms)
