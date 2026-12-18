---
name: dependency-fp10-r14
description: |
  Sequential Processing for Complete Model Assembly with Reused Wall Operations
---

### Provisional Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules:**  
1. **Room Boundaries First:** `trace_rooms` must precede `build_floor_slabs` to establish room boundaries for slab creation.  
2. **Wall Network Integration:** `wall_network` (from `weld_endpoints`) is a prerequisite for wall operations.  
3. **Final Publication Condition:** `publish` is valid only when `floor_slabs`, `wall_solids`, and `walls_with_openings` are in the inventory.  

**Applicability:**  
This sequence applies to instances where the starting_stock includes `assembled_plan`, `door_positions`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.  

**Unresolved Cases:**  
- **Alternative Order:** Could `build_wall_footprints` be delayed? The evidence does not test this.  
- **Tool Redundancy:** Is `stitch_sheets` redundant if `metric_mosaic` is present? Its role is untested.  

**Cited Trajectory:**  
- **R14:** Observes successful completion via `trace_rooms → build_floor_slabs → build_wall_footprints → [reuse skill: extrude_and_cut | when: wall_footprints and door_positions available | provides: wall_solids and walls_with_openings] → publish`.  

**Note:** This skill is context-specific to the given instance and cannot generalize to all workflows.
