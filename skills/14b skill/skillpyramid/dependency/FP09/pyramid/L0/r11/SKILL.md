---
name: dependency-fp09-r11
description: |
  Provisional Skill: Room Floor Slab Fabrication Workflow
---

### Provisional Skill: Room Floor Slab Fabrication Workflow

**Supported Rule:**  
To deliver floor slabs for enclosed rooms, the following sequence is required:  
1. **Stitch drawing fragments** (`stitch_sheets`) to assemble a unified plan.  
2. **Extract wall axes** (`extract_wall_axes`) and **split intersections** (`split_intersections`) to define structural geometry.  
3. **Weld endpoints** (`weld_endpoints`) to form a connected wall network.  
4. **Trace room boundaries** (`trace_rooms`) using the wall network.  
5. **Build floor slabs** (`build_floor_slabs`) based on identified room boundaries.  
6. **Publish** once `floor_slabs` is confirmed in inventory.  

**Applicability:**  
This workflow is valid for work orders targeting `floor_slabs` when starting with fragmented inputs (`east_metric`, `west_metric`, `source_sheets`). The trajectory **R11** confirms this sequence succeeds with 7 steps and 1 publication call.  

**Unresolved Cases:**  
- **Untested possibilities:** Alternative paths (e.g., calibrating fragments first via `calibrate_east_sheet`/`calibrate_west_sheet`) are not ruled out but untested in this case.  
- **Evidence rules out:** Directly building slabs without tracing rooms (`trace_rooms`) is invalid, as `room_boundaries` is a required input for `build_floor_slabs` (per trajectory R11's step 6).  

**Alternative Explanations:**  
Other workflows might exist if additional calibration steps (`calibrate_mosaic`) or wall footprint construction (`build_wall_footprints`) are required, but these are not confirmed here.
