---
name: dependency-fp07-r07
description: |
  Skill: **Door Position Resolution Dependency**
---

### Skill: **Door Position Resolution Dependency**  
**Applicability:** When the target deliverable requires `door_positions` and the inventory includes `assembled_plan`, `split_axes`, or `wall_axes`, the missing step is resolving door positions via `resolve_door_positions` before publication.  

**Observations:**  
- Trajectory R07 failed to produce `door_positions`, which was the required output for the task.  
- Steps completed included `stitch_sheets`, `extract_wall_axes`, and `split_intersections`, but none generated `door_positions`.  
- The final `publish` action was rejected due to missing `door_positions`.  

**Untested Possibility:**  
The untested possibility is that `resolve_door_positions` must be executed after `split_intersections` to locate openings in model coordinates. This step was omitted in the trajectory.  

**Evidence Rules Out:**  
The evidence rules out the possibility that `door_positions` could be derived from earlier steps (e.g., `assembled_plan` or `split_axes`), as these tools do not produce the required output.  

**Alternative Explanations:**  
- If `resolve_door_positions` were executed, it might have generated `door_positions`, but this was not tested in the trajectory.  
- The failure could also stem from missing prior steps (e.g., `trace_rooms` or `extrude_walls`), but the trajectory does not include such steps.  

**Note:** This skill is provisional and applies only to cases where `door_positions` is explicitly required. A single example cannot establish a universal rule.
