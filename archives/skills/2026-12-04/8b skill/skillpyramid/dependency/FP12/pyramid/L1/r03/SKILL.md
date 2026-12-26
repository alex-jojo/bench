---
name: dependency-fp12-r03
description: |
  Generate floor slabs using resolved wall geometry and room boundaries.
---

# Generate Floor Slabs Using Resolved Wall Geometry

## Purpose  
Create floor slabs by leveraging resolved wall networks and room boundaries.  

## When to Use  
After assembling plan fragments (`stitch_sheets`) and calibrating metric alignment (`calibrate_mosaic`). Requires valid wall geometry and room definitions.  

## Inputs / Expected Context  
- `assembled_plan` (from `stitch_sheets`)  
- `metric_mosaic` (from `calibrate_mosaic`)  
- `source_sheets` (from `calibrate_east_sheet` and `calibrate_west_sheet`)  
- `wall_network` (derived from `weld_endpoints`)  

## Workflow  
1. Execute `extract_wall_axes` to derive wall axes from the assembled plan  
2. Use `split_intersections` to divide axes at crossings  
3. Run `weld_endpoints` to form continuous wall network  
4. [reuse skill: resolve-door-positions | when: wall_network formed | provides: door positions]  
5. Apply `trace_rooms` to identify room boundaries  
6. Execute `build_floor_slabs` to generate final output  

## Verification  
Confirm `floor_slabs` appears in `available_outputs` after execution.  

## Constraints / Guardrails  
- Requires complete wall network for accurate room tracing  
- Cannot operate without validated room boundaries  
- Must follow calibration and assembly steps in sequence  

## Output  
`floor_slabs` - Constructed floor slabs with defined room boundaries
