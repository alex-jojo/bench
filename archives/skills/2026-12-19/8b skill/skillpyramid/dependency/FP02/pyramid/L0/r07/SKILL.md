---
name: dependency-fp02-r07
description: |
  Skill: Resolving Door Positions Requires Explicit Tool Use
---

### Skill: Resolving Door Positions Requires Explicit Tool Use  
**Supported Rule**: To deliver `door_positions`, the `resolve_door_positions` tool must be applied after wall structures are defined (e.g., `wall_network` or `wall_solids`) and before publication.  
**Applicability**: This rule applies when the target output is `door_positions` and the inventory lacks this artifact.  
**Unresolved Case**: If `wall_solids` or `wall_network` are absent, alternative paths (e.g., deriving positions from `assembled_plan`) might exist, but the evidence here rules out such shortcuts.  
**Cited Evidence**:  
- Trajectory R07 failed publication because `door_positions` was missing from `available_outputs` (step 4).  
- No step in the trajectory used `resolve_door_positions`, which is the sole tool producing this output.  
- The inventory after step 3 included `wall_network` but not `door_positions`, confirming the tool’s necessity.  

**Alternative Explanation**: If `wall_solids` were present instead of `wall_network`, could `cut_openings` indirectly infer door positions? However, `cut_openings` produces `walls_with_openings`, not positional data, so this is ruled out.
