---
name: dependency-fp04-r05
description: |
  Provisional Skill: Resolving Door Positions Before Cutting Openings
---

### Provisional Skill: Resolving Door Positions Before Cutting Openings

**Observations from Trajectory R05**  
- The required output `walls_with_openings` was achieved by executing `cut_openings` after `resolve_door_positions` (step 2).  
- `resolve_door_positions` produced `door_positions`, which was necessary to inform the cutting operation.  
- The starting_stock included `wall_solids`, confirming that wall generation was already complete.  

**Established Rule**  
In this case, resolving door positions (`resolve_door_positions`) is a **required precursor** to cutting openings (`cut_openings`) when the deliverable requires `walls_with_openings`.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `resolve_door_positions` is always required (e.g., if door positions were precomputed in starting_stock).  
- **Ruled Out**: Repeating prior steps (e.g., `extrude_walls` or `build_wall_footprints`) was unnecessary, as the inventory already included `wall_solids`.  

**Alternative Explanations**  
- The `trace_rooms` step (step 1) may have contextualized room boundaries but was not directly tied to the door-cutting workflow. Its relevance to the deliverable remains unproven by this trajectory.  

**Applicability**  
This rule applies when `walls_with_openings` is the target and `door_positions` is not present in starting_stock. Single-instance evidence does not generalize to all cases.  

**Cited Trajectory**  
- R05: `resolve_door_positions` → `cut_openings` → `publish` (task success).
