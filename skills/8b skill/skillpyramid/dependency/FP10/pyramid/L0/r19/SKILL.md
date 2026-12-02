---
name: dependency-fp10-r19
description: |
  Skill: Sequential Construction of Floor and Wall Elements with Door Openings
---

### Skill: Sequential Construction of Floor and Wall Elements with Door Openings  
**Supported Rules:**  
1. **Floor Slabs and Wall Footprints Must Precede Wall Extrusion:**  
   - `build_floor_slabs` and `build_wall_footprints` must be executed before `extrude_walls` to generate `wall_solids`. This is evidenced by the trajectory (R19) where these steps are completed sequentially, and `wall_solids` appears in the inventory after `build_wall_footprints`.  
   - **Applicability:** Required for creating full-height walls (`wall_solids`) from footprints.  

2. **Door Position Resolution and Openings Require Wall Solids:**  
   - `resolve_door_positions` and `cut_openings` depend on `wall_solids` (produced by `extrude_walls`). In trajectory R19, `door_positions` and `walls_with_openings` are generated after `wall_solids` is available.  
   - **Applicability:** Necessary to incorporate door openings into walls.  

3. **Final Publication Requires All Components:**  
   - `publish` is valid only when `floor_slabs`, `wall_solids`, `walls_with_openings`, and other prerequisites (e.g., `assembled_plan`, `room_boundaries`) are present. Trajectory R19 confirms this, as publication succeeds after all required outputs are in the inventory.  

**Unresolved Cases:**  
- **Alternative Order for Wall Construction:** Could `extrude_walls` be executed without `build_wall_footprints`? The trajectory rules this out, but no evidence exists for alternative workflows.  
- **Dependency on Wall Network:** While `wall_network` is in starting_stock, its role in subsequent steps (e.g., `build_wall_footprints`) is not explicitly tested.  

**Citations:**  
- Trajectory R19 steps 1–5 demonstrate the sequence of operations and output dependencies.  
- Observations confirm that missing prerequisites (e.g., `wall_solids`) would block subsequent steps.  

**Limitations:**  
This skill applies to the specific instance (FP10) and assumes the starting_stock includes critical preconditions like `wall_network` and `metric_mosaic`. Other configurations may require adjustments.
