---
name: dependency-fp02-r10
description: |
  Provisional Skill: Wall Model Preparation Workflow with Shared Fabrication
---

# Wall Model Preparation with Shared Fabrication

## Purpose  
Prepare wall footprints and delegate wall-opening generation to the shared `generate-walls-with-openings` skill to produce `walls_with_openings`.  

## When to Use  
When wall footprints are built and endpoints are welded, to trigger the shared wall-opening fabrication workflow.  

## Inputs / Expected Context  
- `wall_footprints` (produced by `build_wall_footprints`)  
- `wall_network` (produced by `weld_endpoints`)  

## Workflow  
1. Execute `build_wall_footprints` to generate `wall_footprints` from plan data.  
2. Use `weld_endpoints` to join wall segments into a connected `wall_network`.  
3. [reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings] to fabricate walls with openings.  

## Verification  
Confirm `walls_with_openings` is in the inventory before proceeding to publication.  

## Constraints / Guardrails  
- `build_wall_footprints` must precede `weld_endpoints` (footprints required for endpoint welding).  
- The shared `generate-walls-with-openings` must be called only after `wall_network` is complete.  
- This skill assumes `wall_footprints` and `wall_network` are already available; it does not handle their generation.  

## Output  
`walls_with_openings` (wall solids with scheduled openings).
