---
name: dependency-fp05-r06
description: |
  Skill: Resolving Door Positions Precedes Cutting Openings
---

### Skill: Resolving Door Positions Precedes Cutting Openings  
**Supported Rule**: To produce `walls_with_openings`, the operation `resolve_door_positions` must be completed before `cut_openings`.  
**Applicability**: This sequence is required when door positions are not pre-defined in the starting inventory (e.g., `door_positions` is not in `starting_stock`). The trajectory confirms that `resolve_door_positions` generates the necessary input for `cut_openings`.  
**Unresolved Cases**: If `door_positions` were already available (e.g., from prior processing or starting_stock), `resolve_door_positions` might be optional. However, the evidence here rules out skipping it when `door_positions` is not pre-existing.  
**Citation**: Trajectory `R06` shows `resolve_door_positions` (step 6) precedes `cut_openings` (step 7), producing `walls_with_openings` as the final output. Alternative explanations (e.g., using pre-existing `door_positions`) are excluded by the absence of such an output in `starting_stock`.
