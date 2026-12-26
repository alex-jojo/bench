---
name: dependency-fp06-r11
description: |
  Wall Model Assembly Sequence with Reuse
---

# Wall Model Assembly Sequence with Reuse  

## Purpose  
Assemble wall geometry with openings by composing wall network construction, extrusion, and door positioning  

## When to Use  
When delivering `walls_with_openings` from calibrated plan geometry and assembled plan data  

## Inputs / Expected Context  
- `assembled_plan` (from starting_stock)  
- `metric_mosaic` (from starting_stock or calibrate_mosaic)  

## Workflow  
1. [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall network]  
2. **`build_wall_footprints`** (creates `wall_footprints` from `wall_network`)  
3. **`extrude_walls`** (generates `wall_solids` from `wall_footprints`)  
4. **`resolve_door_positions`** (maps openings to `door_positions`)  
5. **`cut_openings`** (applies `door_positions` to `wall_solids`, producing `walls_with_openings`)  

## Verification  
Confirm `walls_with_openings` is present in inventory after execution  

## Constraints / Guardrails  
- Cannot repeat prior steps (single-use processing)  
- Requires valid `assembled_plan` with calibrated geometry  
- Must precede operations requiring connected wall topology  
- `metric_mosaic` must be available in inventory for axis calibration  

## Output  
`walls_with_openings` (wall solids with scheduled openings)
