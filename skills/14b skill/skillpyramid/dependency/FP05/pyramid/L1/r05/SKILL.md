---
name: dependency-fp05-r05
description: |
  Provisional Skill: Door Position Calibration Workflow with Reused Wall Network
---

### Provisional Skill: Door Position Calibration Workflow with Reused Wall Network

**Established Rules**  
- To deliver `door_positions`, the `resolve_door_positions` tool must be executed.  
- This requires prior completion of `wall_solids` (via `extrude_walls`) and `assembled_plan` (via `stitch_sheets`).  
- `resolve_door_positions` depends on wall geometry and scheduled openings, which are not automatically inferred from `split_axes` or `wall_axes` alone.  

**Observations from Trajectory R05**  
- The attempt to `publish` failed because `door_positions` was not in the confirmed inventory.  
- The trajectory included `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but skipped `extrude_walls` and `resolve_door_positions`.  
- The evidence rules out that `door_positions` can be generated without explicitly calling `resolve_door_positions`.  

**Untested Possibilities**  
- Whether `resolve_door_positions` could use alternative inputs (e.g., `wall_network` from `weld_endpoints`) instead of `wall_solids`.  
- If `cut_openings` (requiring `wall_solids`) is optional for door-positioning tasks.  

**Constraints**  
- A single example (R05) cannot confirm that `resolve_door_positions` is *always* required or *never* sufficient. Alternative paths remain plausible but unvalidated.

## Purpose
Generate door positions for openings by reusing a preconstructed wall network and validating against wall solids.

## When to Use
When calibrating door placements in wall solids, requiring a unified wall network and assembled plan context.

## Inputs / Expected Context
- `wall_axes` (from extract_wall_axes)
- `assembled_plan` (from stitch_sheets)
- [reuse skill: wall-network-construction | when: preparing wall geometry | provides: wall_network]

## Workflow
1. Reuse wall-network-construction to generate a connected wall network from `wall_axes` and `assembled_plan` → produces `wall_network`
2. Generate full-height wall solids using `extrude_walls` → produces `wall_solids`
3. Locate each scheduled opening in model coordinates using `resolve_door_positions` → produces `door_positions`

## Verification
Confirm `door_positions` is present in available_outputs and validated against `wall_solids` geometry.

## Constraints / Guardrails
- Must follow `wall_network` → `extrude_walls` → `resolve_door_positions` order; skipping `extrude_walls` may produce invalid door positions.
- Cannot reuse incomplete or unvalidated `wall_axes` inputs.
- Output is irreversibly consumed by downstream operations like `cut_openings` or `trace_rooms`.

## Output
`door_positions` - Coordinates of all scheduled openings in the wall solids.
