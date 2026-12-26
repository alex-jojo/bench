---
name: dependency-fp12-r12
description: |
  Provisional Skill: Floor-Plan Completion Sequence
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules**:  
1. **Required Processing Order**: To achieve a successful publication of a complete model, the following steps must be executed in sequence:  
   - `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `publish`.  
   This sequence ensures all components (floors, walls with openings, door positions) are integrated into the model.  

2. **Dependency Validation**:  
   - `floor_slabs` and `wall_solids` (via `extrude_walls`) are prerequisites for the final model.  
   - `cut_openings` depends on `resolve_door_positions` and `wall_solids` to position openings accurately.  

**Observations Establish**:  
- The trajectory (R12) confirms that completing these steps incrementally increases the `process_score`, with the final `publish` action accepted.  
- Starting stock (e.g., `assembled_plan`, `metric_mosaic`, `wall_network`) provides foundational data, but additional processing is required to fulfill the target.  

**Untested Possibilities**:  
- Alternative sequences (e.g., `extrude_walls` before `build_wall_footprints`) may or may not work. This trajectory does not rule out such variations.  
- Skipping steps like `split_intersections` or `stitch_sheets` (which were not used here) might still yield a valid model, though this instance does not test those paths.  

**Unruled Cases**:  
- The example does not confirm whether `metric_mosaic` or `assembled_plan` are strictly required for publication or if their absence could be compensated by other outputs.  
- The role of `source_sheets` in the starting stock remains unexplored in this trajectory.  

**Caveat**:  
A single successful trajectory does not establish universal rules. Other workflows might achieve the target via different dependencies or orders. This skill applies to the observed conditions in **R12** but does not generalize to all scenarios.
