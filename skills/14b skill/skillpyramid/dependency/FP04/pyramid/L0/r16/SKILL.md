---
name: dependency-fp04-r16
description: |
  Provisional Skill: Floor-Plan Model Assembly Workflow
---

### Provisional Skill: Floor-Plan Model Assembly Workflow

**Supported Rules**  
1. **Floor and Wall Construction Sequence**:  
   - *Build floor slabs* (`build_floor_slabs`) must precede wall operations to establish the base structure.  
   - *Extrude walls* (`extrude_walls`) requires prior wall footprints (`build_wall_footprints`) and wall axes (`extract_wall_axes`), which are inferred from the starting_stock.  

2. **Door Opening Integration**:  
   - *Resolve door positions* (`resolve_door_positions`) must occur before *cutting openings* (`cut_openings`) to ensure accurate placement in wall solids.  

3. **Publication Requirements**:  
   - The deliverable `complete_model` requires `floor_slabs` and `walls_with_openings` in the inventory. These are confirmed in trajectory **R16** (steps 1–5) before submission via `publish`.  

**Applicability**  
- This workflow applies to tasks requiring room floors, walls, and scheduled openings. Starting_stock elements like `assembled_plan`, `wall_network`, and `split_axes` (from trajectory R16) bypass redundant preprocessing.  

**Unresolved Cases**  
- **Order Flexibility**: While `build_wall_footprints` and `extrude_walls` are sequential here, the rules do not confirm if `resolve_door_positions` could precede `cut_openings` in alternate configurations.  
- **Dependency Gaps**: No evidence rules out whether `metric_mosaic` or `room_boundaries` (from starting_stock) directly influence the success of `walls_with_openings`.  

**Citations**  
- Trajectory **R16** confirms that completing `build_floor_slabs`, `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and `cut_openings` enables valid submission.  
- The process_score progression (0.166 → 1.0) validates these steps as required for `complete_model`.
