---
name: dependency-fp03-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of calibrating fragments (east/west sheets), stitching them into an assembled plan, extracting wall axes, splitting intersections, welding endpoints into a wall network, tracing room boundaries, and finally building floor slabs is required to produce `floor_slabs` for all enclosed rooms.  

**Observed Conditions:**  
- Calibration of east/west sheets (`east_metric`, `west_metric`) and stitching fragments into `assembled_plan` are prerequisites for wall axis extraction and room tracing.  
- Splitting intersections (`split_axes`) and welding endpoints (`wall_network`) ensure coherent wall geometry for room boundary tracing (`room_boundaries`).  
- `build_floor_slabs` is the final step, confirmed by successful publication (`publication_accepted`) after all intermediate outputs (`floor_slabs`) are generated.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could alternative tools (e.g., `calibrate_mosaic`) replace `stitch_sheets` for assembling fragments? The trajectory uses `stitch_sheets`, but `calibrate_mosaic` (producing `metric_mosaic`) is not invoked, leaving this path unverified.  
- **Ruled-Out:** Reusing `wall_solids` or `walls_with_openings` before `wall_network` would violate rules, as `weld_endpoints` is explicitly required to form a connected wall network.  

**Alternative Explanations:**  
- The order of `split_intersections` before `weld_endpoints` ensures axes are split before merging endpoints, avoiding geometric conflicts.  
- `trace_rooms` depends on `wall_network` and `room_boundaries`, which are derived from earlier steps, confirming no shortcuts exist to bypass these intermediate outputs.  

**Applicability:**  
This skill applies to work orders requiring floor slab generation from fragmented drawings, ensuring all geometric and structural dependencies are resolved before final output.
