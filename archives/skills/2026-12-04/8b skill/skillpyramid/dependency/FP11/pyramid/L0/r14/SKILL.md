---
name: dependency-fp11-r14
description: |
  Provisional Skill: Completing a Floor-Plan Model
---

### Provisional Skill: Completing a Floor-Plan Model  
**Supported Rules:**  
1. **Sequence of Operations:**  
   - `trace_rooms` must precede `build_floor_slabs` and `build_wall_footprints` to establish room boundaries and wall footprints.  
   - `extrude_walls` requires `build_wall_footprints` to generate full-height wall solids.  
   - `resolve_door_positions` and `cut_openings` depend on `wall_solids` (produced by `extrude_walls`) to locate and cut openings.  
   - `publish` is valid only when `walls_with_openings` and `floor_slabs` are present in the inventory.  

2. **Inventory Dependencies:**  
   - Starting stock includes `assembled_plan`, `split_axes`, and `wall_network`, which are prerequisites for calibrating fragments (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`). However, these are not used in this trajectory, suggesting alternative workflows may exist.  

**Applicability:**  
This sequence applies to work orders requiring room boundaries, floor slabs, and walls with door openings. It assumes starting stock includes `assembled_plan`, `split_axes`, `wall_network`, and calibration metrics (`east_metric`, `west_metric`).  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence rules this out here, as `wall_solids` is required for door positioning.  
- **Calibration Role:** The `calibrate_east_sheet`/`calibrate_west_sheet` tools are listed in starting stock but unused in this trajectory. Their necessity depends on whether the `assembled_plan` requires alignment of fragments.  
- **Tool Redundancy:** The `stitch_sheets` tool (to register fragments) is absent from the trajectory. Its absence may indicate that `assembled_plan` was already provided in starting stock.  

**Citations:**  
- Trajectory `R14` confirms the validity of the sequence: `trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish`.  
- Observations show `walls_with_openings` is the final prerequisite for `publish`, establishing a dependency chain.  

**Note:** This skill is provisional and applies only to the instance `FP11`. Other instances may require different tool orders or starting stock.
