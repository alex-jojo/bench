---
name: dependency-fp12-r17
description: |
  Provisional Skill: **Floor and Wall Construction with Door Positioning**
---

### Provisional Skill: **Floor and Wall Construction with Door Positioning**
**Supported Rules:**  
1. **Sequential Dependency:**  
   - `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` must be executed in this order to ensure wall networks, room boundaries, and door positions are correctly derived from the initial plan.  
   - **Applicability:** Required when starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets` but lacks derived outputs like `wall_network` or `room_boundaries`.  

2. **Publication Threshold:**  
   - `publish` requires `floor_slabs`, `wall_solids`, `door_positions`, and `room_boundaries` to be present in the inventory.  
   - **Applicability:** Valid only if all required outputs are confirmed (e.g., `wall_solids` from `extrude_walls`, `door_positions` from `resolve_door_positions`).  

**Unresolved Cases:**  
- **Publication Rejection:** The trajectory’s final `publish` step failed despite all required outputs being present. This suggests an untested possibility that additional validation (e.g., alignment checks, missing `wall_openings` or `metric_mosaic` calibration) might be required for acceptance.  
- **Alternative Explanation:** The rejection could stem from an unaccounted dependency (e.g., missing `wall_axes` or `split_axes`), though the inventory at step 8 included these.  

**Caveats:**  
- This sequence does not guarantee success (as evidenced by the rejected publication).  
- The example does not establish a universal rule; other workflows might require additional steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet` for mosaic alignment).  

**Cited Trajectory:** R17 (FP12) observes that all required outputs were generated but publication failed, preserving the possibility of untested conditions.
