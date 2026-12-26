---
name: dependency-fp04-r03
description: |
  Provisional Skill: Room Floor Slab Generation
---

### Provisional Skill: Room Floor Slab Generation

**Supported Rule:**  
To generate floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using the traced boundaries.  

**Applicability:**  
This sequence is valid when the starting inventory includes `assembled_plan` (from stitched fragments) and `metric_mosaic` (calibrated drawing). The steps assume wall geometry is already resolved (via prior operations like `stitch_sheets`, `calibrate_east_sheet`, `calibrate_west_sheet`).  

**Observations from Trajectory R03:**  
- `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` successfully produced `floor_slabs` (confirmed in `available_outputs` after Step 5).  
- `trace_rooms` depends on a complete wall network (`wall_network`), which requires prior processing of axes and intersections.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Could `floor_slabs` be generated directly from `room_boundaries` without prior wall network processing? (Not confirmed; this trajectory assumes wall geometry is prerequisite.)  
- **Ruled Out:** No need for `build_wall_footprints` or `extrude_walls` in this task (as `wall_network` suffices for slab generation).  

**Reservations:**  
A single trajectory cannot confirm that wall network processing is *always* required. Alternative paths (e.g., using `metric_mosaic` directly) remain untested.
