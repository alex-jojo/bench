---
name: dependency-fp12-r06
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rules**:  
1. **Path to `walls_with_openings`**: Requires `wall_solids` and `door_positions` as inputs.  
   - `wall_solids` is produced by `extrude_walls`.  
   - `door_positions` is produced by `resolve_door_positions`.  
   - `cut_openings` combines these to generate `walls_with_openings`.  
2. **Avoid `build_wall_footprints`**: This step was invalid in this trajectory, as it led to a candidate void and was not part of the required sequence.  

**Applicability**:  
- Valid when the target is `walls_with_openings` and the inventory includes `wall_network` (from `weld_endpoints`).  
- Requires prior steps: `stitch_sheets`, `calibrate_mosaic`, `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `build_wall_footprints` be valid in other contexts (e.g., if wall footprints were a prerequisite)? The evidence here rules it out for this instance.  
- **Missing Dependencies**: If `wall_solids` or `door_positions` are absent, `cut_openings` cannot proceed.  

**Citation**:  
- Trajectory `R06` shows `build_wall_footprints` failed (step 6), invalidating its use.  
- Observations confirm `walls_with_openings` was never produced, highlighting the necessity of `extrude_walls` and `resolve_door_positions` instead.  

**Note**: This skill does not establish a universal rule but identifies a valid sequence for this instance, avoiding the dead end caused by `build_wall_footprints`.
