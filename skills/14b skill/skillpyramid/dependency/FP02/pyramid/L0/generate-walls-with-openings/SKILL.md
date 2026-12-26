---
name: generate-walls-with-openings
description: |
  Generate walls_with_openings by delegating to [reuse skill: generate-walls-with-openings | when: wall_solids + door_positions | provides: walls_with_openings]
---

# Wall Opening Fabrication (Shared Atomic Core)

## Purpose  
Delegate wall-opening fabrication to a shared atomic operation encapsulating extrude_walls → resolve_door_positions → cut_openings.  

## When to Use  
When wall_solids (from extrude_walls) and door_positions (from resolve_door_positions) are available, to produce walls_with_openings for deliverables requiring wall openings.  

## Inputs / Expected Context  
- `wall_solids` (produced by `extrude_walls`)  
- `door_positions` (produced by `resolve_door_positions`)  

## Workflow  
[reuse skill: generate-walls-with-openings | when: wall_solids + door_positions | provides: walls_with_openings]  

## Verification  
Confirm `walls_with_openings` is in the inventory before proceeding to publication.  

## Constraints / Guardrails  
- `extrude_walls` must precede `resolve_door_positions` (wall_solids required for door positioning).  
- `cut_openings` cannot be repeated; reusing it with missing inputs voids the candidate.  
- This skill assumes wall_solids and door_positions are already available; it does not handle their generation.  

## Output  
`walls_with_openings` (wall solids with scheduled openings).
