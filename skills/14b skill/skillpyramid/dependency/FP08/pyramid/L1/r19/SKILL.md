---
name: dependency-fp08-r19
description: |
  Provisional Skill: Wall Opening Preparation Workflow
---

### Provisional Skill: Wall Opening Preparation Workflow

**Observed Rule**:  
To deliver walls with scheduled openings cut (`walls_with_openings`), the sequence **extrude_walls → [reuse skill: wall-network-and-room-boundary-generation | when: wall_axes available | provides: wall_network] → resolve_door_positions → cut_openings** is required. This chain produces the necessary intermediate outputs (`wall_solids`, `door_positions`) to finalize `walls_with_openings`.

**Applicability**:  
- **Dependencies**:  
  - `extrude_walls` must generate `wall_solids` from `wall_footprints` (present in starting_stock).  
  - `resolve_door_positions` maps openings to model coordinates, enabling `cut_openings` to apply them to `wall_solids`.  
  - `cut_openings` directly produces the required deliverable.  

- **Inventory Constraints**:  
  Submission (`publish`) is only valid after `walls_with_openings` is confirmed in available_outputs.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `resolve_door_positions` be deferred until after `cut_openings`? (Not ruled out by this trajectory.)  
- **Evidence-Ruled Out**: Reusing pre-existing `wall_solids` (not in starting_stock) or skipping `extrude_walls` would fail, as `wall_solids` is explicitly required for `cut_openings`.  

**Trajectory Support**:  
- **R19**: Steps 1–3 confirm the sequence `extrude_walls` → [reuse skill: wall-network-and-room-boundary-generation] → `resolve_door_positions` → `cut_openings` succeeds, with `process_score` incrementing to 1.0 upon publication.  

**Alternative Explanations**:  
Other workflows (e.g., using `wall_network` instead of `wall_solids`) are not tested here but remain plausible unless constrained by tool definitions.
