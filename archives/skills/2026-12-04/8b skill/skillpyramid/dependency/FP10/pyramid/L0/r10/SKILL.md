---
name: dependency-fp10-r10
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rule**:  
To complete a floor-plan model, the following steps must be executed in this order:  
1. Resolve door positions (`resolve_door_positions`) to determine openings.  
2. Trace room boundaries (`trace_rooms`) to identify enclosed spaces.  
3. Build floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`) for structural bases.  
4. Extrude walls into solids (`extrude_walls`) and cut openings (`cut_openings`) using resolved door positions.  
5. Publish the complete model (`publish`) once all components (floor slabs, walls with openings, room boundaries, and calibrated assemblies) are present.  

**Applicability**:  
This sequence applies when the starting inventory includes `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`, and the target deliverable requires full-height walls with door openings.  

**Unresolved Cases**:  
- **Alternative Order**: The trajectory assumes `build_floor_slabs` precedes `build_wall_footprints`. While this works here, the evidence does not rule out swapping these steps in other instances (e.g., prioritizing walls first).  
- **Calibration Steps**: Tools like `calibrate_east_sheet` or `calibrate_west_sheet` are absent in this trajectory, suggesting they may not be required for this specific instance or could be redundant if `metric_mosaic` is already available.  

**Cited Observations**:  
- Trajectory R10 successfully completes the task by following this sequence, with all required outputs (`floor_slabs`, `wall_solids`, `walls_with_openings`, `room_boundaries`) accumulating step-by-step.  
- The final `publish` action is valid only after all components are in the inventory, confirming the necessity of prior steps.  

**Note**: This rule is provisional and derived from a single successful trajectory. Variations in starting stock or deliverable requirements may necessitate adjustments.
