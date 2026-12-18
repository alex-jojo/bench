---
name: dependency-fp06-r12
description: |
  Provisional Skill: Floor Slab Construction Workflow
---

### Provisional Skill: Floor Slab Construction Workflow  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `floor_slabs`, the following steps must occur in order:  
   - `weld_endpoints` (to create `wall_network`)  
   - `build_wall_footprints` (to generate `wall_footprints`)  
   - `trace_rooms` (to identify `room_boundaries`)  
   - `build_floor_slabs` (to deliver `floor_slabs`).  
   **Applicability:** Valid in cases where `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, and `wall_axes` are present in starting_stock.  

2. **Exclusion of Unnecessary Steps:** Tools like `calibrate_east_sheet`, `resolve_door_positions`, or `extrude_walls` are not required in this trajectory, suggesting they are irrelevant to the current deliverable.  

**Unresolved Cases:**  
- **Alternative Pathways:** The absence of `room_boundaries` in starting_stock implies `trace_rooms` is critical here, but other workflows might bypass it (e.g., using `wall_network` directly).  
- **Tool Redundancy:** `split_intersections` or `stitch_sheets` are not used, but their absence does not invalidate their potential role in other configurations.  

**Citations:**  
- Trajectory `R12` (steps 1–5) confirms the sequence produces `floor_slabs` without irreparable failures.  
- Observations in steps 1–4 validate intermediate outputs (`wall_network`, `wall_footprints`, `room_boundaries`) as prerequisites for `build_floor_slabs`.  

**Note:** This skill applies to the specific instance `FP06` and does not generalize to all scenarios.
