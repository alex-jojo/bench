---
name: dependency-fp11-r01
description: |
  Provisional Skill: Floor Slab Delivery Workflow
---

### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Calibrate missing fragments** (e.g., `calibrate_west_sheet` when `west_metric` is missing).  
2. **Stitch sheets** (`stitch_sheets`) to assemble a unified plan (`assembled_plan`).  
3. **Process wall geometry**:  
   - Extract wall axes (`extract_wall_axes`).  
   - Split intersections (`split_intersections`).  
   - Weld endpoints into a network (`weld_endpoints`).  
4. **Trace room boundaries** (`trace_rooms`) to define slab areas.  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries.  
6. **Publish** only when `floor_slabs` is confirmed in inventory.  

**Applicability (Trajectory R01):**  
- Observed dependencies: `trace_rooms` → `build_floor_slabs` (room boundaries are prerequisites for slab generation).  
- `stitch_sheets` was required to combine `east_metric` (from starting_stock) and `west_metric` (post-calibration).  

**Unresolved Cases:**  
- **Untested possibility:** Could `floor_slabs` be generated without `trace_rooms` if room boundaries are inferred from `wall_network` directly?  
- **Evidence rules out:** Reusing incomplete wall data (e.g., skipping `split_intersections` or `weld_endpoints`) as it would leave `wall_network` unformed, blocking `trace_rooms`.  

**Alternative Explanations Preserved:**  
- If `assembled_plan` were pre-supplied, `stitch_sheets` might be skipped.  
- `calibrate_east_sheet` was not needed here (as `east_metric` was in starting_stock), but its necessity depends on initial inventory.  

**Observations Cited:**  
- Trajectory R01 confirmed `trace_rooms` → `build_floor_slabs` as a valid chain.  
- `publish` succeeded only after `floor_slabs` was in inventory, per work order rules.
