---
name: dependency-fp08-r20
description: |
  Provisional Skill: Floor-Plan Completion Workflow
---

### Provisional Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Floor Slabs and Walls Must Be Built Before Openings**:  
   - `build_floor_slabs` and `extrude_walls` must precede `cut_openings` to ensure structural components exist for openings.  
   - *Observation (R20, Step 2)*: `wall_solids` (from `extrude_walls`) is a prerequisite for `cut_openings`.  

2. **Door Position Resolution is Required for Openings**:  
   - `resolve_door_positions` must occur before `cut_openings` to define opening locations.  
   - *Observation (R20, Step 3–4)*: `door_positions` (from Step 3) is a direct input to `cut_openings` (Step 4).  

3. **Publication Depends on Complete Artifact Set**:  
   - `publish` requires `walls_with_openings`, `floor_slabs`, and other base outputs (e.g., `assembled_plan`, `room_boundaries`).  
   - *Observation (R20, Step 5)*: `walls_with_openings` is finalized before publication.  

**Unresolved Cases**:  
- **No Doors Scenario**: If no door openings are scheduled, `resolve_door_positions` and `cut_openings` may be omitted. However, this trajectory does not test this case.  
- **Alternative Calibration Paths**: The use of `metric_mosaic` (from starting_stock) bypasses `calibrate_east_sheet`/`calibrate_west_sheet`, but this is valid only if the mosaic is pre-aligned.  

**Applicability**: This workflow applies when the starting_stock includes `assembled_plan`, `wall_network`, and `room_boundaries`, and the target requires walls with openings and floor slabs.  

**Caveats**:  
- A single successful trajectory does not confirm these steps are universally required (e.g., workflows with pre-existing openings or different calibration methods may vary).  
- Missing intermediate outputs (e.g., no `door_positions`) would invalidate `cut_openings`, but this is not tested here.  

**Cited Trajectory**: R20 (FP08) demonstrates the workflow’s validity under the recorded conditions.
