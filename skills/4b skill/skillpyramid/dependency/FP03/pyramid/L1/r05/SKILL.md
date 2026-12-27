---
name: dependency-fp03-r05
description: |
  **Provisional Skill:**
---

The trajectory confirms that the required output `walls_with_openings` is achieved by sequentially executing `extrude_walls` (generating `wall_solids`), `trace_rooms` (identifying `room_boundaries`), `resolve_door_positions` (locating `door_positions`), and finally `cut_openings` (producing `walls_with_openings`). The final `publish` step succeeds, validating the deliverable.  

# Resolve Wall Openings

## Purpose
Generate walls with scheduled openings by aligning door positions with wall structures.

## When to Use
When wall_solids, room_boundaries, and door_positions are available to define openings in wall structures.

## Inputs / Expected Context
- wall_solids: Wall structures for opening placement
- room_boundaries: Enclosed room boundaries
- door_positions: Scheduled door openings aligned with wall axes

## Workflow
1. Verify wall_solids and room_boundaries are available in the inventory
2. Execute extrude_walls to generate wall_solids
3. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
4. Apply cut_openings to modify wall_solids with door positions
5. Confirm walls_with_openings is produced and confirmed in the inventory
6. Trigger publish when walls_with_openings is accepted

## Verification
Check that walls_with_openings is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_solids and room_boundaries to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_axes and split_axes context

## Output
walls_with_openings: Wall structures with scheduled door openings
