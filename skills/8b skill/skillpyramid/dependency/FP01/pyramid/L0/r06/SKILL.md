---
name: dependency-fp01-r06
description: |
  Provisional Skill: **Floor Slab Construction Dependency**
---

### Provisional Skill: **Floor Slab Construction Dependency**  
**Supported Rule**: To complete the task of delivering floor slabs for enclosed rooms, the sequence must include calibrating both fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), extracting wall axes (`extract_wall_axes`), and explicitly building floor slabs (`build_floor_slabs`) before publication.  

**Observations**:  
- The trajectory successfully executed `calibrate_west_sheet`, `stitch_sheets`, and `extract_wall_axes`, producing intermediate outputs (`west_metric`, `assembled_plan`, `wall_axes`).  
- The final `publish` step failed because `floor_slabs`—the required deliverable—was absent from the inventory.  
- The process score incrementally increased with valid steps but plateaued at 0.375, confirming the missing critical operation (`build_floor_slabs`).  

**Distinguished Cases**:  
- **Ruled Out**: Publishing without `floor_slabs` is invalid (confirmed by the rejected publication).  
- **Untested Possibility**: Alternative paths (e.g., skipping wall axes extraction) might yield results, but the evidence here prioritizes the sequence involving `extract_wall_axes` as necessary for downstream steps.  

**Unresolved Case**: The absence of `build_floor_slabs` in the trajectory does not definitively prove it is always required, but it is the only missing step in the required output chain. Other steps (e.g., `resolve_door_positions`, `cut_openings`) are unrelated to the floor slab task.  

**Citation**: Trajectory `R06` (FP01) demonstrates that `floor_slabs` must be explicitly generated to satisfy the work order’s target.
