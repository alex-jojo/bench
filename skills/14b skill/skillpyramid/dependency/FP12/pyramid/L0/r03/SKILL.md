---
name: dependency-fp12-r03
description: |
  Provisional Skill: Room Floor Slab Workflow
---

### Provisional Skill: Room Floor Slab Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve crossings in axes.  
3. **Weld endpoints** (`weld_endpoints`) to form connected wall networks (`wall_network`).  
4. **Trace rooms** (`trace_rooms`) to identify room boundaries (`room_boundaries`).  
5. **Build floor slabs** (`build_floor_slabs`) using room boundaries as input.  
6. **Publish** (`publish`) when `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R03). The steps rely on processing wall geometry before slab generation, ensuring room boundaries are derived from a resolved wall network.  

**Unresolved Cases:**  
- **Untested possibilities:** Could `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` be bypassed if `metric_mosaic` already encodes sufficient spatial data?  
- **Evidence rules out:** Directly building `floor_slabs` without prior `trace_rooms` (as `room_boundaries` are explicitly required for slab placement).  

**Observations from R03:**  
- All steps earned reward 1, confirming their necessity for task success.  
- `process_score` incremented with each required operation, validating the sequence.  
- Final submission succeeded only after `floor_slabs` was confirmed in inventory.  

**Alternative Explanations:**  
Other trajectories might bypass `split_intersections` if axes are pre-resolved, or use `stitch_sheets` to derive `assembled_plan` first. However, R03’s success confirms this specific dependency chain for the given starting stock.
