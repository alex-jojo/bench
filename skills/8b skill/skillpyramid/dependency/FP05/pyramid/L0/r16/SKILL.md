---
name: dependency-fp05-r16
description: |
  Provisional Skill: **Sequential Processing for Complete Model Assembly**
---

### Provisional Skill: **Sequential Processing for Complete Model Assembly**

**Supported Rules:**  
1. **Wall Construction Hierarchy:**  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to generate `wall_solids` and `walls_with_openings`.  
   - *Applicability:* When wall footprints and door positions are prerequisites for wall solids and openings.  
   - *Unresolved:* Does this hierarchy apply universally, or is it contingent on starting stock (e.g., absence of pre-existing wall solids)?  

2. **Door Integration Dependency:**  
   - `resolve_door_positions` must precede `cut_openings` to localize openings in model coordinates.  
   - *Applicability:* When door scheduling is explicit in the starting stock (e.g., `source_sheets`).  
   - *Unresolved:* Could `cut_openings` operate without `door_positions` if openings are defined elsewhere (e.g., via `assembled_plan`)?  

3. **Room Tracing Context:**  
   - `trace_rooms` requires `walls_with_openings` and `wall_network` to define room boundaries.  
   - *Applicability:* When rooms are enclosed by walls with openings.  
   - *Unresolved:* Could `trace_rooms` bypass `cut_openings` if openings are inferred from `wall_network` alone?  

4. **Floor Slab Finalization:**  
   - `build_floor_slabs` must occur after all wall-related steps to ensure spatial alignment.  
   - *Applicability:* When floor slabs depend on finalized wall geometries.  
   - *Unresolved:* Could floor slabs be constructed earlier if decoupled from wall workflows?  

**Evidence-Based Exclusions:**  
- **Calibration Steps (`calibrate_east_sheet`, `calibrate_west_sheet`):** Not used in this trajectory, suggesting they are irrelevant when `assembled_plan` and `split_axes` are already present in starting stock.  
- **Redundant Operations:** Repeating steps (e.g., `extrude_walls`) voids the candidate, confirming single-use constraints.  

**Alternative Explanations:**  
- The absence of `metric_mosaic` or `stitch_sheets` implies the assembled plan was pre-registered, bypassing calibration.  
- `trace_rooms` might alternatively use `room_boundaries` directly from `assembled_plan` if rooms are explicitly defined.  

**Applicability Constraints:**  
This skill assumes starting stock includes `assembled_plan`, `wall_network`, and `source_sheets`. Variations in starting stock (e.g., missing `wall_footprints`) would require divergent workflows.  

**Citation:**  
Trajectory `R16` (FP05) demonstrates the sequence as valid, but no single example confirms universal rules.
