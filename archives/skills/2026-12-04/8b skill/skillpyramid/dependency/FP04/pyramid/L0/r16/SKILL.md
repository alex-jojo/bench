---
name: dependency-fp04-r16
description: |
  Skill: Constructing a Complete Floor-Plan Model
---

### Skill: Constructing a Complete Floor-Plan Model  
**Supported Rules**:  
1. **Sequential Dependencies**:  
   - `build_floor_slabs` must precede `extrude_walls` and `cut_openings` to ensure floor slabs and wall solids are available for subsequent operations.  
   - `resolve_door_positions` requires `wall_solids` (produced by `extrude_walls`) to locate openings accurately.  
   - `cut_openings` depends on `wall_solids` and `door_positions` to generate `walls_with_openings`.  
   - `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`, etc.) from the starting stock and intermediate steps.  

2. **Inventory Validation**:  
   - The starting stock includes `assembled_plan`, `metric_mosaic`, `room_boundaries`, and `split_axes`, which are prerequisites for calibrating and resolving spatial relationships.  
   - `wall_network` and `wall_axes` (from starting stock) enable wall extrusion and door positioning.  

**Untested Possibilities**:  
- Alternative sequences (e.g., resolving door positions before extruding walls) may or may not work. This trajectory validates one valid path but does not rule out others.  
- The role of `calibrate_east_sheet`/`calibrate_west_sheet` in aligning fragments is untested here, as `assembled_plan` was already in the starting stock.  

**Ruled-Out Cases**:  
- Repeating completed operations (e.g., re-extruding walls after `wall_solids` is already present) would void the candidate, as observed in the trajectory’s strict adherence to irreversible steps.  
- Missing inputs (e.g., attempting `cut_openings` without `door_positions`) would fail, but this case does not test such scenarios.  

**Observations**:  
- Trajectory **R16** successfully completes the work order by following the sequence:  
  `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
- All intermediate outputs are retained in `available_outputs`, confirming no redundant or conflicting steps.  

**Limitations**:  
- This example does not establish universal rules (e.g., whether `stitch_sheets` is always required).  
- Alternative explanations (e.g., using `calibrate_mosaic` instead of `assembled_plan`) remain untested.  

**Applicability**:  
Valid for cases where starting stock includes `assembled_plan`, `room_boundaries`, and `wall_network`, and where door openings are resolved via `resolve_door_positions` after wall extrusion.
