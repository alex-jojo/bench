---
name: wall-network-construction
description: |
  Construct a connected wall network by resolving intersections and joining endpoints.
---

# Wall Network Construction

## Purpose
Generate a topologically connected wall network from extracted wall axes by splitting intersections and welding endpoints.

## When to Use
When preparing wall geometry for door positioning, extrusion, or room boundary tracing. Required before operations dependent on a unified wall structure.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets, if needed for context)

## Workflow
[reuse skill: wall-network-construction | when: wall axes require topological resolution | provides: connected wall network]
1. Split wall axes at crossings and junctions using `split_intersections` → produces `split_axes`
2. Join coincident endpoints into a connected wall network using `weld_endpoints` → produces `wall_network`

## Verification
Confirm `wall_network` is present in available_outputs and validated as a continuous structural framework.

## Constraints / Guardrails
- Must follow `split_intersections` → `weld_endpoints` order; reversing may produce invalid geometry.
- Cannot reuse incomplete or unvalidated `wall_axes` inputs.
- Output is irreversibly consumed by downstream operations like `extrude_walls` or `resolve_door_positions`.

## Output
`wall_network` - A topologically connected representation of all wall elements in the plan.
