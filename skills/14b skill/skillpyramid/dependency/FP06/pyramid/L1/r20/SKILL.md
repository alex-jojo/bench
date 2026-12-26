---
name: dependency-fp06-r20
description: |
  Provisional Skill: Floor-Plan Model Assembly Sequence
---

### Provisional Skill: Floor-Plan Model Assembly Sequence

**Established Dependencies (from trajectory R20):**  
1. **Wall Footprints → Wall Solids → Openings → Room Boundaries → Floor Slabs**  
   - `build_wall_footprints` (step 1) precedes `extrude_walls` (step 2) to generate `wall_solids`, which are then cut with `cut_openings` (step 3) to produce `walls_with_openings`.  
   - `trace_rooms` (step 4) depends on `walls_with_openings` to define `room_boundaries`, which are required for `build_floor_slabs` (step 5).  

2. **Publication Requires**  
   - `floor_slabs` (from step 5) and `walls_with_openings` (from step 3) must be in the inventory before `publish` (step 6).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `stitch_sheets` or calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are necessary if `assembled_plan` and `metric_mosaic` are absent from starting_stock.  
- **Ruled Out:** No evidence supports that `split_intersections` or `weld_endpoints` are required here, as `wall_network` was already in starting_stock.  

**Limitations:**  
- This sequence applies only to the case where `assembled_plan`, `door_positions`, and `wall_network` are pre-existing. Alternative paths may exist if starting_stock differs.  
- A single trajectory cannot confirm universal dependencies (e.g., whether `trace_rooms` could precede `cut_openings` in other configurations).  

# Floor-Plan Model Assembly Sequence

## Purpose
Assemble a complete floor-plan model by generating wall solids, defining room boundaries, and creating floor slabs.

## When to Use
When assembling a floor-plan model from pre-existing wall footprints and calibrated geometry.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock)
- `metric_mosaic` (from starting_stock or calibrate_mosaic)
- [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall topology]

## Workflow
1. Construct wall footprints using `build_wall_footprints`
2. Extrude wall footprints into full-height solids using `extrude_walls`
3. Cut scheduled openings in wall solids using `cut_openings`
4. Identify enclosed rooms and their boundaries using `trace_rooms`
5. Build room floor slabs using `build_floor_slabs`
6. Publish the final model using `publish`

## Verification
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before execution

## Constraints / Guardrails
- Cannot be repeated once completed (single-use processing)
- Requires valid `assembled_plan` with calibrated geometry
- Must precede operations requiring connected wall topology
- If wall network is needed, use [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall topology]

## Output
`floor_slabs` and `walls_with_openings` (complete floor-plan model components)
