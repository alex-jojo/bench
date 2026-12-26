---
name: dependency-fp02-r19
description: |
  Cut Openings in Walls (Revised with Shared Subskill)
---

# Cut Openings in Walls  

## Purpose  
Delegate wall-opening fabrication to the shared subskill `generate-walls-with-openings` to ensure consistent production of `walls_with_openings`.  

## When to Use  
When `wall_footprints` are available and wall-opening fabrication is required for deliverables.  

## Inputs / Expected Context  
- `wall_footprints` (produced by `build_wall_footprints`)  

## Workflow  
1. [reuse skill: generate-walls-with-openings | when: wall_solids and door_positions available | provides: walls_with_openings]  

## Verification  
Check that `walls_with_openings` is present in the inventory as a prerequisite for `publish`.  

## Constraints / Guardrails  
- This skill assumes `wall_footprints` are already available; it does not handle their generation.  
- Reusing `generate-walls-with-openings` with missing inputs will void the candidate.  

## Output  
`walls_with_openings` (wall solids with scheduled openings), generated via the shared subskill.
