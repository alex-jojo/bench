---
name: dependency-fp10-r16
description: |
  Provisional Skill: **Extrude Walls Before Cutting Openings** with Wall Network Preparation
---

# Extrude Walls Before Cutting Openings (with Prerequisites)

## Purpose
Generate `walls_with_openings` by extruding walls and cutting openings, building on a pre-prepared wall network and door positions.

## When to Use
When generating `walls_with_openings` after ensuring wall network and door positions are available via shared preparation workflows.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)
- `wall_network` and `door_positions` (from `wall-network-and-door-position-preparation`)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: wall network and door positions required | provides: wall_network and door_positions]
2. **Build wall footprints** (`build_wall_footprints`) to establish base geometry.
3. **Build floor slabs** (`build_floor_slabs`) to define room floors.
4. **Trace rooms** (`trace_rooms`) to identify room boundaries.
5. **Extrude walls** (`extrude_walls`) to generate full-height wall solids.
6. **Cut openings** (`cut_openings`) to create door/window cutouts in walls.

## Verification
Confirm `walls_with_openings` is present in the confirmed inventory after execution.

## Constraints / Guardrails
- Requires `wall_network` and `door_positions` as prerequisites.
- Must execute `extrude_walls` before `cut_openings`; reordering voids the candidate.
- Single-use operations; repeating steps voids the only candidate.

## Output
- `walls_with_openings` (wall solids with cutouts)
