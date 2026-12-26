---
name: dependency-fp07-r09
description: |
  Provisional Skill: Floor-Plan Model Completion
---

### Provisional Skill: Floor-Plan Model Completion

**Supported Rules**  
- **Required Sequence**: To deliver `complete_model`, the workflow must include:  
  1. **Extrude walls** (`extrude_walls`) from `wall_network` to produce `wall_solids`.  
  2. **Cut openings** (`cut_openings`) using `door_positions` to generate `walls_with_openings`.  
  3. Ensure `floor_slabs` (produced by `build_floor_slabs`) and `walls_with_openings` are in the inventory before submission.  

**Applicability**  
- Observed in **trajectory R09**:  
  - `build_floor_slabs` and `resolve_door_positions` were executed, but `extrude_walls` and `cut_openings` were missing.  
  - `publish` failed because `walls_with_openings` (required for `complete_model`) were not in the inventory.  
- **Starting_stock** included `wall_network`, which is a prerequisite for `extrude_walls`.  

**Unresolved Cases**  
- **Untested possibility**: Whether `extrude_walls` requires additional inputs (e.g., `wall_axes` or `split_axes`) beyond `wall_network`.  
- **Evidence rules out**: Direct use of `wall_footprints` (produced by `build_wall_footprints`) to bypass `extrude_walls` and `cut_openings`.  

**Alternative Explanations**  
- The failure to submit in R09 might also depend on unverified dependencies of `cut_openings` (e.g., whether `door_positions` alone suffices or if `wall_solids` must be explicitly generated).  

**Trajectory Evidence**  
- **R09**: `publish` rejected due to missing `walls_with_openings`, confirming the necessity of `extrude_walls` → `cut_openings` for deliverable completeness.
