---
name: dependency-fp05-r14
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rule**:  
To deliver `walls_with_openings`, the following sequence is required:  
1. **[reuse skill: wall-network-construction | when: preparing wall geometry | provides: wall_network]**  
2. **Build wall footprints** (`build_wall_footprints`) to define structural boundaries.  
3. **Extrude walls** (`extrude_walls`) to create full-height solids.  
4. **Resolve door positions** (`resolve_door_positions`) to locate openings in model coordinates.  
5. **Cut openings** (`cut_openings`) to finalize the wall geometry.  

**Applicability**:  
- Confirmed by trajectory **R14**, where these steps succeeded with no irreversible failures.  
- All intermediate outputs (`wall_network`, `wall_solids`, `door_positions`) were prerequisites for `cut_openings`.  
- Submission via `publish` was valid only after `walls_with_openings` was confirmed in `available_outputs`.  

**Unresolved Cases**:  
- **Untested possibility**: Could `split_intersections` and `weld_endpoints` be skipped if `wall_axes` already form a network? (Not ruled out; trajectory R14 did not test this.)  
- **Evidence rules out**: Reusing incomplete `wall_axes` (e.g., unsplit or unwelded) to extrude walls, as this would fail `cut_openings` dependency.  

**Alternative Explanations**:  
- Other sequences (e.g., reordering `resolve_door_positions` before `extrude_walls`) might work if `door_positions` depend only on `assembled_plan` (not tested here).  
- The role of `stitch_sheets` or `calibrate_mosaic` is unclear in this instance, as they were not used in R14.  

**Trajectory Reference**:  
- R14 steps 1–6 demonstrate the validated path to `walls_with_openings`.
