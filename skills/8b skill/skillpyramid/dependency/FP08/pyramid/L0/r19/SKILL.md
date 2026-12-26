---
name: dependency-fp08-r19
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first extrude walls to create `wall_solids`, then resolve door positions to determine opening locations, and finally cut openings using the resolved positions.  
**Applicability:** Valid for tasks requiring scheduled openings in wall solids, given `wall_footprints` and `door_positions` as prerequisites.  
**Observations:**  
- Trajectory **R19** confirms this sequence works: `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully generates `walls_with_openings` (process_score 1.0).  
- **Untested Possibility:** Could `cut_openings` operate without `door_positions` in alternative configurations?  
- **Evidence Rules Out:** The trajectory’s success depends on `resolve_door_positions` preceding `cut_openings`; omitting it would void the workflow (as seen in failed episodes).  
**Alternative Explanations:** Other workflows might exist for different input sets (e.g., pre-defined openings), but this sequence is valid for the given conditions.  
**Caveat:** A single example cannot confirm this is the only valid pathway.
