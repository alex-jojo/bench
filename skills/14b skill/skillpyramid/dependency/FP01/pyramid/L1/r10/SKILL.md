---
name: dependency-fp01-r10
description: |
  Floor-Plan Model Completion with Reused Plan Preparation
---

# Floor-Plan Model Completion with Reused Plan Preparation  

## Purpose  
Deliver a complete floor-plan model with rooms and door openings by reusing the plan-preparation-workflow to generate foundational plan data before executing task-specific operations  

## When to Use  
When preparing a floor-plan model requiring room boundaries, wall networks, and calibrated plan data as prerequisites for door positioning, floor slabs, and wall openings  

## Inputs / Expected Context  
- Starting stock with at least one calibrated fragment (east_metric/west_metric)  
- Unassembled drawing fragments (source_sheets)  
- No prior wall network or room boundaries  

## Workflow  
1. [reuse skill: plan-preparation-workflow | when: plan calibration and room boundary generation needed | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
2. Extrude full-height wall solids using `extrude_walls` → produces `wall_solids`  
3. Locate scheduled openings in model coordinates using `resolve_door_positions` → produces `door_positions`  
4. Cut openings in wall solids using `cut_openings` → produces `walls_with_openings`  
5. Build room floor slabs using `build_floor_slabs` → produces `floor_slabs`  
6. Publish final model with all required artifacts confirmed in inventory  

## Verification  
Confirm presence of:  
- `assembled_plan` (from plan-preparation-workflow)  
- `split_axes` (from plan-preparation-workflow)  
- `wall_network` (from plan-preparation-workflow)  
- `room_boundaries` (from plan-preparation-workflow)  
- `walls_with_openings` (from cut_openings)  
- `floor_slabs` (from build_floor_slabs)  

## Constraints / Guardrails  
- Plan-preparation-workflow must execute first to provide `room_boundaries` for `build_floor_slabs`  
- Repeating prior operations (e.g., re-running `extrude_walls`) voids the candidate  
- Requires at least one calibrated fragment (east_metric or west_metric) in starting_stock  

## Output  
Complete floor-plan model with:  
- Calibrated plan data (`assembled_plan`, `split_axes`, `wall_network`, `room_boundaries`)  
- Wall solids with openings (`walls_with_openings`)  
- Floor slabs (`floor_slabs`)
