---
name: dependency-fp01-r09
description: |
  Provisional Skill: Floor-Plan Model Assembly with Plan Preparation Reuse
---

### Provisional Skill: Floor-Plan Model Assembly with Plan Preparation Reuse

**Supported Rules**  
1. **Wall and Floor Construction Sequence**:  
   - [reuse skill: plan-preparation-workflow | when: starting_stock lacks assembled_plan, split_axes, wall_network, room_boundaries | provides: assembled_plan, split_axes, wall_network, room_boundaries]  
   - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `build_floor_slabs` → `publish`  
   *Observations (R09):* All required outputs (`walls_with_openings`, `room_boundaries`, `floor_slabs`) were generated in this order, enabling final publication.  

2. **Dependency on Pre-Existing Inventory**:  
   - Starting stock may include `assembled_plan`, `split_axes`, `wall_network`, and metrics (`east_metric`, `west_metric`). If missing, plan preparation workflow is triggered.  
   *Observations (R09):* Tools like `stitch_sheets` or `calibrate_mosaic` were unused, as their outputs were already present.  

3. **Publication Triggers**:  
   - `publish` succeeds only when `walls_with_openings`, `room_boundaries`, and `floor_slabs` are confirmed.  
   *Observations (R09):* Final inventory included all required artifacts before submission.  

**Unresolved Cases**  
- **Alternative Paths**: Could `weld_endpoints` or `split_intersections` replace `trace_rooms`? Untested; evidence does not rule this out.  
- **Reordering**: Could `build_floor_slabs` precede `cut_openings`? Unconfirmed; R09’s success depends on the observed sequence.  

**Evidence**  
- Trajectory R09: All steps earned reward=1, with process_score=1.0 at publication.  
- Invalid actions (e.g., repeating `extrude_walls`) would void the candidate, as seen in other episodes.  

**Applicability**  
- This skill applies to tasks requiring `complete_model` with doors and rooms. Adjustments may be needed if starting_stock lacks `wall_network` or `split_axes`.
