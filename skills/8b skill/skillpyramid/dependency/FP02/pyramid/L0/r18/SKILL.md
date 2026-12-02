---
name: dependency-fp02-r18
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence for Generating Walls with Openings**  
To produce `walls_with_openings`, the following steps must be executed in order:  
1. **Build wall footprints** (`build_wall_footprints`) to establish foundational wall outlines.  
2. **Extrude walls** (`extrude_walls`) into full-height solids (`wall_solids`).  
3. **Resolve door positions** (`resolve_door_positions`) to determine opening locations in model coordinates.  
4. **Cut openings** (`cut_openings`) using resolved door positions to finalize `walls_with_openings`.  

---

### Observations and Applicability  
- **Established by R18**: The trajectory successfully generates `walls_with_openings` via the above sequence, validated by the final `publish` acceptance.  
- **Required Inputs**: The starting stock includes `wall_network` and `wall_axes`, but the process explicitly requires `build_wall_footprints` and `extrude_walls` to create `wall_solids`, which are prerequisites for `cut_openings`.  
- **Untested Possibility**: Could `resolve_door_positions` be bypassed if openings are predefined? The evidence does not rule this out, but the observed success depends on resolving positions.  
- **Ruled Out**: Skipping `build_wall_footprints` or `extrude_walls` would leave no solids to cut, invalidating `cut_openings`.  

---

### Alternative Explanations  
- **Tool Dependencies**: `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **Instance-Specific Rule**: This sequence works for `FP02`, but other instances may vary (e.g., pre-existing `walls_with_openings` or different calibration steps).  

**Citation**: Trajectory `R18` (successful publication of `walls_with_openings` via the sequence).
