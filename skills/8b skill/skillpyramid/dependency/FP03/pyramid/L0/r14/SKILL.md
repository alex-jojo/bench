---
name: dependency-fp03-r14
description: |
  Skill: Sequential Processing for Complete Model Assembly
---

### Skill: Sequential Processing for Complete Model Assembly  
**Supported Rules**:  
1. **Wall Foundation First**: `build_wall_footprints` → `extrude_walls` → `cut_openings` (walls_with_openings) is required to create structurally valid walls with openings.  
2. **Room Boundaries and Floors**: `trace_rooms` → `build_floor_slabs` ensures rooms are defined before floors are constructed.  
3. **Door Integration**: `resolve_door_positions` must precede `cut_openings` to align openings with door placements.  
4. **Final Publication**: `publish` depends on all artifacts (`walls_with_openings`, `floor_slabs`, `room_boundaries`, `assembled_plan`) being present.  

**Observations Establish**:  
- The trajectory validates that the sequence of operations in R14 (steps 1–7) satisfies the required output `complete_model` for the target deliverable.  
- `cut_openings` (step 6) depends on `resolve_door_positions` (step 5) and `wall_solids` (step 2), confirming dependency chains.  
- `publish` (step 7) is only valid when all required artifacts are in `available_outputs`, as evidenced by the terminal `publication_accepted` status.  

**Untested Possibilities**:  
- Alternative ordering of `trace_rooms` and `build_floor_slabs` might still yield valid results, though this trajectory confirms their current sequence.  
- Replacing `cut_openings` with direct wall modification tools (not in the toolset) could be viable but is untested here.  

**Ruled Out**:  
- Skipping `resolve_door_positions` would prevent `cut_openings` from functioning, as evidenced by the dependency in step 6.  
- Reusing incomplete outputs (e.g., `wall_footprints` without `extrude_walls`) would void the candidate, as seen in the irreversible failure rule.  

**Applicability**: This skill applies to instances with similar starting_stock (e.g., `assembled_plan`, `split_axes`, `wall_network`) and target deliverables requiring walls, rooms, and openings. Alternative explanations (e.g., different calibration steps) are preserved but untested.  

**Citation**: Trajectory R14 (FP03) demonstrates the validated sequence, with `process_score` reaching 1.0 upon successful publication.
