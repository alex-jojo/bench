---
name: dependency-fp02-r03
description: |
  Provisional Skill: Wall Model Construction with Reuse
---

# Wall Model Construction with Reuse

## Purpose  
Construct wall models with openings by first creating wall networks and then reusing the shared wall-opening fabrication process.

## When to Use  
When `wall_network` is available (via `extract_wall_axes` → `split_intersections` → `weld_endpoints`) and wall openings are required for deliverables.

## Inputs / Expected Context  
- `wall_network` (produced by `extract_wall_axes` → `split_intersections` → `weld_endpoints`)  
- `wall_footprints` (produced by `build_wall_footprints`)  

## Workflow  
1. Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network`.  
2. [reuse skill: generate-walls-with-openings | when: wall_footprints is available | provides: walls_with_openings]  

## Verification  
Confirm `walls_with_openings` is in the inventory before proceeding to publication.  

## Constraints / Guardrails  
- `wall_network` must be produced before reusing `generate-walls-with-openings`.  
- `wall_footprints` must be available as input for `generate-walls-with-openings` (via `build_wall_footprints`).  
- `generate-walls-with-openings` assumes `wall_solids` and `door_positions` are generated internally (via `extrude_walls` and `resolve_door_positions`).  
- This skill does not handle `wall_solids` or `door_positions` generation; it delegates to `generate-walls-with-openings` for the full workflow.  

## Output  
`walls_with_openings` (wall solids with scheduled openings).
