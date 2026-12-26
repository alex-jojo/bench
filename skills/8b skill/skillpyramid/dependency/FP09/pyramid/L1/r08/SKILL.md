---
name: dependency-fp09-r08
description: |
  Skill: Completing a Floor-Plan Model
---

### Skill: Completing a Floor-Plan Model  
**Supported Rules**:  
1. **[reuse skill: wall-network-calibration-and-construction | when: fragments are calibrated and assembled | provides: wall_network]**: This skill handles fragment calibration, sheet stitching, axis splitting, and endpoint welding to create a coherent wall network.  
2. **Resolve Door Positions → Cut Openings**: Door positions (`door_positions`) must be applied to wall solids to generate `walls_with_openings`, a required artifact for the final model.  
3. **Trace Rooms → Build Floor Slabs**: Room boundaries (`room_boundaries`) are prerequisites for constructing floor slabs (`floor_slabs`).  

**Applicability**:  
- The trajectory **R08** demonstrates that stitching sheets and extracting axes are foundational but insufficient.  
- The rejection of publication in **R08** rules out skipping **`cut_openings`** (to create `walls_with_openings`) and **`extrude_walls`** (to generate `wall_solids`). These steps are critical for integrating door openings into walls.  
- **Unresolved Case**: The trajectory omitted `extrude_walls` and `cut_openings`, leaving `wall_network` without solid geometry. This suggests that `wall_solids` must precede `cut_openings` to enable openings.  

**Alternative Explanations**:  
- The rejection might also stem from missing `metric_mosaic` (calibration of the assembled plan), though the trajectory’s starting stock included `east_metric` and `west_metric`.  
- `build_floor_slabs` could depend on `wall_solids` and `room_boundaries`, both of which were incomplete in **R08**.  

**Citation**: Trajectory **R08** (failed publication) confirms that `cut_openings` and `extrude_walls` are required but untested in this instance.
