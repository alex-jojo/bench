---
name: dependency-fp02-r14
description: |
  Provisional Skill: Wall Model Construction with Openings (Revised)
---

# Wall Model Construction with Openings

## Purpose  
Construct wall footprints, generate walls with openings via reuse, and prepare for publication.

## When to Use  
When starting_stock lacks `wall_footprints` and `walls_with_openings`, but requires the latter for deliverables. Assumes `wall_network` is available for footprint derivation.

## Inputs / Expected Context  
- `wall_network` (from starting_stock)  
- No prior `wall_footprints` or `walls_with_openings`  

## Workflow  
1. Execute `build_wall_footprints` to derive wall footprints from `wall_network`.  
2. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]  
   - This encapsulates: `extrude_walls` → `resolve_door_positions` → `cut_openings`  
3. Confirm `walls_with_openings` is available before proceeding to `publish`.

## Verification  
Ensure `walls_with_openings` is in confirmed inventory to enable publication.

## Constraints / Guardrails  
- `build_wall_footprints` must precede the reuse reference (wall_footprints required for wall_solids generation).  
- Reuse reference assumes `wall_footprints` is generated internally by `generate-walls-with-openings`.  
- Do not repeat `extrude_walls`, `resolve_door_positions`, or `cut_openings` directly; use the shared skill exclusively.

## Output  
`walls_with_openings` (wall solids with scheduled openings).
