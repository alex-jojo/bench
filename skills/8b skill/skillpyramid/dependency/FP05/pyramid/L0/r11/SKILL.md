---
name: dependency-fp05-r11
description: |
  Provisional Skill: Door Position Resolution via Wall Network Integration
---

### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Supported Rules:**  
1. **Sequence Dependency:** To produce `door_positions`, the operations `extract_wall_axes` → `split_intersections` → `weld_endpoints` must precede `resolve_door_positions`. This ensures a coherent wall network (`wall_network`) for accurate door placement.  
   - **Observation (R11):** `resolve_door_positions` succeeded only after `wall_network` was available (Step 4).  
   - **Applicability:** Required when `assembled_plan`, `east_metric`, and `west_metric` are present but `door_positions` is missing.  

2. **Single-Use Processing:** Reusing intermediate outputs (e.g., `wall_axes`, `split_axes`) is valid, but repeating operations (e.g., `extract_wall_axes`) would void the candidate.  
   - **Observation (R11):** No repeated operations were attempted; all steps used unique, completed outputs.  

**Unresolved Cases:**  
- **Alternative Path:** Could `resolve_door_positions` bypass `weld_endpoints` if `wall_solids` were available?  
  - **Evidence Rules Out:** `wall_solids` are not in the starting stock or intermediate outputs of R11.  
  - **Untested Possibility:** If `wall_solids` existed, `cut_openings` might precede `resolve_door_positions`, but this requires additional inputs not present here.  

**Caveats:**  
- This sequence assumes the starting stock includes `assembled_plan`, `east_metric`, and `west_metric`. Variations in initial inputs may require different steps (e.g., `calibrate_mosaic` for aligned fragments).  
- The success of R11 does not confirm this sequence is universally optimal; other trajectories might achieve `door_positions` via unobserved paths.  

**Citation:** Trajectory R11 (Steps 1–5) demonstrates the validity of this skill under the given conditions.
