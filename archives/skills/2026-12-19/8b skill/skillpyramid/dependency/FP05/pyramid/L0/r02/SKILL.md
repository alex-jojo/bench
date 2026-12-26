---
name: dependency-fp05-r02
description: |
  Skill: Sequential Processing for Floor Slabs
---

### Skill: Sequential Processing for Floor Slabs  
**Supported Rule:**  
To deliver `floor_slabs`, the following steps must be executed in order:  
1. **Stitch sheets** (`stitch_sheets`) to create an assembled plan.  
2. **Extract wall axes** (`extract_wall_axes`) from the assembled plan.  
3. **Split intersections** (`split_intersections`) to refine axes.  
4. **Weld endpoints** (`weld_endpoints`) to form a wall network.  
5. **Build wall footprints** (`build_wall_footprints`) using the network.  
6. **Trace rooms** (`trace_rooms`) to identify room boundaries.  
7. **Build floor slabs** (`build_floor_slabs`) based on room boundaries.  

**Applicability:**  
This sequence is valid when starting stock includes `east_metric`, `west_metric`, and `source_sheets`, and the target is `floor_slabs`. The trajectory (R02) confirms this workflow produces the required output without voiding candidates.  

**Unresolved Cases:**  
- **Alternative order:** Could `trace_rooms` be executed before `build_wall_footprints`? The trajectory rules this out, as `wall_footprints` is a prerequisite for `trace_rooms`.  
- **Missing steps:** If `split_intersections` is skipped, `wall_network` cannot be formed, blocking subsequent steps.  
- **Parallel paths:** No evidence exists to confirm if steps like `calibrate_mosaic` or `resolve_door_positions` could substitute for this sequence.  

**Observation Cite:**  
Trajectory R02’s success validates the sequence, while missing any step (e.g., omitting `stitch_sheets`) would leave `assembled_plan` unavailable, halting downstream processing.
