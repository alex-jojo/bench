---
name: dependency-fp03-r07
description: |
  Provisional Skill for Instance FP03 with shared workflow reuse
---

# Provisional Skill for Instance FP03  

## Purpose  
Delegate floor_slabs and room_boundaries generation to the atomic workflow `calibrate-stitch-process-axes-trace-build`  

## When to Use  
When starting with uncalibrated drawing fragments and needing floor_slabs for enclosed rooms as a core output  

## Inputs / Expected Context  
- Uncalibrated east/west drawing fragments (source_sheets)  
- Starting_stock containing west_metric/east_metric calibration data  

## Workflow  
1. [reuse skill: calibrate-stitch-process-axes-trace-build | when: starting with uncalibrated fragments and needing floor_slabs | provides: floor_slabs and room_boundaries]  

## Verification  
Confirm presence of both floor_slabs and room_boundaries in inventory after execution  

## Constraints / Guardrails  
- Strictly narrower than skills requiring additional steps like door position resolution or wall extrusion  
- Cannot be used if wall_solids or door_positions are already required in the workflow  
- Reuse only when starting_stock lacks pre-processed wall_network or room_boundaries  

## Output  
- floor_slabs (room floor geometry)  
- room_boundaries (enclosed space definitions)
