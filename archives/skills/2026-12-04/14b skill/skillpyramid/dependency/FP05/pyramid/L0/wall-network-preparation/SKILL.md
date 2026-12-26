---
name: wall-network-preparation
description: |
  Generate connected wall network from assembled plan fragments
---

# Wall Network Preparation

## Purpose
Create a connected wall network (`wall_network`) by stitching fragments, extracting axes, splitting intersections, and joining endpoints.

## When to Use
When assembling wall geometry for tasks requiring connected wall segments (e.g., door positioning, floor slabs, or openings).

## Inputs / Expected Context
- `assembled_plan` (from `stitch_sheets`)
- `east_metric` and `west_metric` (from calibration steps)
- Tools: `extract_wall_axes`, `split_intersections`, `weld_endpoints`

## Workflow
1. [reuse skill: wall-network-preparation | when: plan assembly | provides: connected wall network]
2. Stitch drawing fragments into unified `assembled_plan` using `stitch_sheets`
3. Extract wall axes across the plan with `extract_wall_axes`
4. Split axes at crossings and junctions using `split_intersections`
5. Join coincident endpoints into connected wall network via `weld_endpoints`

## Verification
Confirm `wall_network` is present in available_outputs after execution

## Constraints / Guardrails
- Must be executed before wall-dependent operations (door positioning, extrusion, etc.)
- Cannot be rerun after completion (single-use processing)
- Requires valid `assembled_plan` with aligned fragments

## Output
`wall_network` (connected wall geometry ready for subsequent operations)
