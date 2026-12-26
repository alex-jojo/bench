---
name: dependency-fp07-r04
description: |
  Skill: Wall Openings Require Extrusion and Cutting
---

### Skill: Wall Openings Require Extrusion and Cutting  
**Applicability**: When the target deliverable is `walls_with_openings`, the required processing sequence involves first generating full-height wall solids (`extrude_walls`) and then cutting openings using resolved door positions (`cut_openings`).  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` because neither `extrude_walls` nor `cut_openings` were executed.  
- The inventory included `wall_network`, `split_axes`, and `door_positions`, but these are prerequisites, not the final deliverable.  
- `resolve_door_positions` was used, but without `wall_solids` (from `extrude_walls`), `cut_openings` could not complete.  

**Untested Possibility**:  
- Could `cut_openings` operate on pre-existing wall footprints (`wall_footprints`) instead of wall solids? The evidence does not confirm or refute this, as the trajectory did not attempt it.  

**Rule**:  
- `walls_with_openings` requires `extrude_walls` → `cut_openings`. This sequence is implied by tool dependencies but not explicitly validated in this instance.  

**Caveat**:  
- A single failure does not prove this is the only valid path. Alternative workflows (e.g., modifying footprints directly) remain possible but untested.
