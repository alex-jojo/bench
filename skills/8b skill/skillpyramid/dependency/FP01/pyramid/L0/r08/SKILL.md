---
name: dependency-fp01-r08
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** If the publication fails after assembling the plan and resolving door positions, then the missing required outputs are `walls_with_openings` and `wall_solids`. This necessitates executing `cut_openings` and `extrude_walls` before publication.  

### Observations:  
- The trajectory successfully generated `assembled_plan`, `door_positions`, `room_boundaries`, `floor_slabs`, and other intermediate outputs but omitted `walls_with_openings` and `wall_solids`.  
- The final `publish` action was rejected, indicating the deliverable `complete_model` was incomplete.  
- The tools `cut_openings` (requires `door_positions`) and `extrude_walls` (requires `wall_network`) were not executed, leaving critical components missing.  

### Untested Possibility vs. Excluded Case:  
- **Untested Possibility:** Perhaps `complete_model` could be achieved without `walls_with_openings` or `wall_solids`, but the evidence rules this out since the rejection occurred despite other outputs.  
- **Excluded Case:** The sequence of steps (stitching, resolving doors, tracing rooms, building floors) is insufficient without wall extrusion and opening cuts, as these are explicitly required by the tool dependencies.  

### Alternative Explanations:  
- If `complete_model` required only `floor_slabs` and `assembled_plan`, the rejection might stem from a misaligned definition of the deliverable. However, the tools `cut_openings` and `extrude_walls` are explicitly tied to walls and openings, making their absence critical.  

### Applicability:  
This rule applies to trajectories where `publish` fails after assembling the plan and resolving door positions, but `walls_with_openings` and `wall_solids` are missing. It does not apply to cases where the deliverable definition excludes walls or openings.  

**Citation:** Trajectory `R08` (FP01), steps 1–8, and the terminal `publication_rejected` outcome.
