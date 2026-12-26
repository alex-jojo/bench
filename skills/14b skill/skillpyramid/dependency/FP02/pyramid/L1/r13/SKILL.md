---
name: dependency-fp02-r13
description: |
  Provisional Skill: Door Position Delivery Requires Resolve Door Positions (Revised)
---

# Door Position Delivery Requires Resolve Door Positions (Revised)

## Purpose  
Ensure `door_positions` are generated as part of wall-opening fabrication via the shared subskill `generate-walls-with-openings`.

## When to Use  
When wall_footprints are available (from prior wall definition steps) and wall-opening fabrication is required, to ensure `door_positions` are generated through the shared workflow.

## Inputs / Expected Context  
- `wall_footprints` (produced by `build_wall_footprints`)

## Workflow  
[reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings including door_positions]

## Verification  
Confirm `door_positions` is in the inventory as an intermediate output of `generate-walls-with-openings`.

## Constraints / Guardrails  
- `build_wall_footprints` must precede reuse of `generate-walls-with-openings` (wall_footprints required for wall extrusion).  
- This skill assumes wall_footprints are already available; it does not handle their generation.  

## Output  
`door_positions` (intermediate output from `generate-walls-with-openings`)
