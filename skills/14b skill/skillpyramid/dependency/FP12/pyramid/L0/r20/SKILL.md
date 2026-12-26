---
name: dependency-fp12-r20
description: |
  Provisional Skill: Floor-Plan Model Completion
---

### Provisional Skill: Floor-Plan Model Completion

**Supported Rule**:  
To deliver a complete floor-plan model with rooms, floors, and walls including scheduled door openings, the required sequence involves:  
1. **`build_wall_footprints`** (to create wall foundations)  
2. **`extrude_walls`** (to generate full-height wall solids)  
3. **`resolve_door_positions`** (to locate openings in model coordinates)  
4. **`cut_openings`** (to finalize wall solids with openings)  
5. **`publish`** (once all required artifacts are confirmed).  

**Applicability**:  
- The starting inventory included `floor_slabs`, `assembled_plan`, and `wall_network`, but `walls_with_openings` was missing. The trajectory explicitly filled this gap by executing the above steps.  
- The `publish` step succeeded only after `walls_with_openings` was produced, confirming it as a required artifact for `complete_model`.  

**Unresolved Cases**:  
- **Untested**: Whether `build_wall_footprints` could be skipped if `wall_network` sufficed (not tested here).  
- **Evidence Rules Out**: Reusing `wall_solids` from prior steps (e.g., `extrude_walls` was required despite `wall_solids` being in starting_stock, implying it was incomplete or outdated).  

**Trajectory ID**: R20  
**Observation**: The process_score increased incrementally with each required operation, peaking at 1.0 upon successful publication.
