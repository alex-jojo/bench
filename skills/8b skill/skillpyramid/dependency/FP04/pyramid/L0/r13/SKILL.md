---
name: dependency-fp04-r13
description: |
  Skill: **Resolving Door Positions is Mandatory Before Publication**
---

### Skill: **Resolving Door Positions is Mandatory Before Publication**

**Supported Rules:**  
To fulfill a task requiring `door_positions` as a deliverable, the `resolve_door_positions` tool must be executed **before** using the `publish` tool. This step is critical because the `door_positions` output is explicitly required by the work order, and its absence invalidates the publication attempt.  

**Applicability:**  
This rule applies to work orders where the target deliverable is `door_positions` and the starting inventory does not include this output. The trajectory demonstrates that omitting `resolve_door_positions` leads to a **publication rejection** (as seen in `R13`), confirming its necessity.  

**Unresolved Cases:**  
- If `door_positions` is already present in the starting inventory, this step may be skipped. However, the provided trajectory does not include such a scenario.  
- Alternative workflows (e.g., deriving door positions from `wall_solids` or `split_axes`) are not tested here and could be viable in other contexts.  

**Evidence:**  
- **Trajectory R13** failed publication because `door_positions` was missing, despite completing steps like `trace_rooms` and `extrude_walls`.  
- The `resolve_door_positions` tool is the only one that produces `door_positions`, making it irreplaceable in this context.  

**Caveat:**  
This rule is provisional and applies specifically to the given instance. A single failure does not establish a universal "always" rule, but it highlights the necessity of `resolve_door_positions` in this case.
