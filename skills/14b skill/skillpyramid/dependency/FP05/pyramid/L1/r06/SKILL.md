---
name: dependency-fp05-r06
description: |
  Provisional Skill: Wall Model Construction Workflow
---

# Wall Model Construction Workflow  

## Purpose  
Construct wall solids with openings by reusing a pre-prepared wall network and executing downstream operations.  

## When to Use  
When the deliverable is `walls_with_openings` and starting stock includes `assembled_plan` + calibrated fragments (`east_metric`, `west_metric`).  

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets`)  
- `east_metric` and `west_metric` (from calibration)  
- Available tools: `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, `cut_openings`  

## Workflow  
1. [reuse skill: wall-network-preparation | when: wall geometry requires connectivity | provides: wall_network]  
2. Build wall footprints using `build_wall_footprints`  
3. Extrude walls to full height with `extrude_walls`  
4. Locate door positions in model coordinates via `resolve_door_positions`  
5. Cut openings in wall solids using `cut_openings`  

## Verification  
Confirm presence of `walls_with_openings` in available_outputs and validate `wall_network` is already confirmed.  

## Constraints / Guardrails  
- `wall-network-preparation` must succeed before this workflow begins (single-use processing)  
- Cannot rerun prior steps (e.g., `extract_wall_axes`) after completion  
- Assumes `assembled_plan` is already validated and aligned  

## Output  
`walls_with_openings` (wall solids with scheduled openings ready for publication)
