---
name: dependency-fp03-r09
description: |
  Sequential Processing for Complete Model Assembly with Reused Room Tracing
---

### Provisional Skill: Sequential Processing for Complete Model Assembly with Reused Room Tracing  
**Supported Rules:**  
1. **Wall Extrusion Precedes Room Tracing:** `extrude_walls` must be executed before [reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries] to ensure wall solids exist for room boundary identification.  
2. **Floor Slabs Require Room Boundaries:** `build_floor_slabs` depends on `room_boundaries` output to align slabs with defined rooms.  
3. **Door Openings Need Resolved Positions:** `cut_openings` requires `resolve_door_positions` to locate openings in model coordinates.  
4. **Final Publication Depends on All Artifacts:** `publish` is valid only when `walls_with_openings`, `floor_slabs`, and `room_boundaries` are present.  

**Observations Establish:**  
- In trajectory R09, the sequence `extrude_walls → [reuse skill: trace-rooms | when: wall_network exists | provides: room_boundaries] → build_floor_slabs → resolve_door_positions → cut_openings → publish` succeeded with starting_stock including `assembled_plan`, `wall_network`, and `split_axes`.  
- The absence of `calibrate_mosaic` or `stitch_sheets` suggests these steps are unnecessary when `assembled_plan` is already available.  

**Untested Possibility vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., calibrating fragments before extruding walls) may work in other contexts.  
- **Ruled Out:** Repeating `extrude_walls` after `walls_solids` is invalid (single-use constraint).  

**Alternative Explanations:**  
- The success of R09 might depend on the pre-existing `assembled_plan` and `wall_network`, which could vary in other instances.  
- `resolve_door_positions` could theoretically precede `cut_openings` in different workflows, but this trajectory’s order was critical for alignment.  

**Note:** This skill applies to cases with similar starting_stock but cannot generalize to all scenarios (e.g., workflows requiring calibration steps).
