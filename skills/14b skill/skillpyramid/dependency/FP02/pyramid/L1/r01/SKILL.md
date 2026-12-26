---
name: dependency-fp02-r01
description: |
  Provisional Skill: Resolve Door Positions via Wall Network Processing
---

# Resolve Door Positions via Wall Network Processing

## Purpose  
Derive door positions in model coordinates (`door_positions`) by calibrating the plan, processing wall axes, and reusing wall-opening generation logic.

## When to Use  
When `assembled_plan` is available and `wall_network` is required to resolve door locations in model coordinates.

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets` or similar)  
- `wall_footprints` (from prior wall definition steps)  

## Workflow  
1. Execute `calibrate_mosaic` to produce `metric_mosaic` for consistent scaling.  
2. Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
3. [reuse skill: generate-walls-with-openings | when: wall_footprints are available | provides: walls_with_openings]  
4. Submit via `publish` once `door_positions` is confirmed in inventory.  

## Verification  
Confirm `door_positions` is in the inventory before proceeding to publication.  

## Constraints / Guardrails  
- `calibrate_mosaic` must precede wall-axis extraction to ensure metric alignment.  
- Reusing `generate-walls-with-openings` assumes `wall_footprints` are available (not generated here).  
- This skill does not handle wall-opening fabrication; it focuses on resolving door positions.  

## Output  
`door_positions` (model coordinates of scheduled openings).
