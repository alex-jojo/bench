---
name: dependency-fp12-r05
description: |
  Skill: Wall Openings Workflow with Door Position Reuse
---

### Skill: Wall Openings Workflow with Door Position Reuse  
**Supported Rule**: To produce `walls_with_openings`, execute `extrude_walls`, then [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions], followed by `cut_openings`.  
**Applicability**: Valid when `wall_solids` (from `extrude_walls`) and door positions (from `resolve_door_positions`) are dependencies for `cut_openings`.  
**Observations**:  
- Trajectory R05 confirms this workflow succeeds: `extrude_walls` generates `wall_solids`, `resolve_door_positions` provides `door_positions`, and `cut_openings` produces `walls_with_openings` (step 3).  
- The starting_stock included `wall_network` and `wall_footprints`, but these are prerequisites for `extrude_walls`, not direct inputs for `cut_openings`.  
**Unresolved Cases**:  
- If `door_positions` were already available externally, could `resolve_door_positions` be skipped? The evidence does not address this, so it remains an untested possibility.  
- Could `cut_openings` operate on non-solid walls (e.g., `wall_footprints`)? Trajectory R05 rules this out, as `cut_openings` requires `wall_solids` (produced by `extrude_walls`).  

**Citation**: Trajectory R05 (steps 1–3) validates the sequence, while the tool descriptions confirm dependencies.

## Purpose
Create walls with openings by first resolving door positions from wall geometry.

## When to Use
After wall extrusion (`extrude_walls`) and before cutting openings (`cut_openings`). Requires wall solids (`wall_solids`) as input.

## Inputs / Expected Context
- `wall_solids` (from `extrude_walls`)
- Validated wall geometry ensuring no missing intersections or endpoints

## Workflow
1. Execute `extrude_walls` to generate `wall_solids`  
2. [reuse skill: resolve-door-positions | when: wall_solids available | provides: door_positions] to determine door coordinates  
3. Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`

## Verification
Confirm `walls_with_openings` appears in `available_outputs` after execution.

## Constraints / Guardrails
- Requires explicit wall solids input  
- Cannot operate on 2D footprints or unconnected axes  
- Must precede `cut_openings` in workflows requiring physical openings
