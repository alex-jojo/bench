---
name: dependency-fp08-r07
description: |
  Skill: **Door Position Resolution Dependency**
---

### Skill: **Door Position Resolution Dependency**
**Rule:** To successfully publish door positions, the `resolve_door_positions` tool must be executed before the `publish` tool.  
**Applicability:** This rule applies when the required output is `door_positions` and the trajectory includes a `publish` step without prior execution of `resolve_door_positions`.  
**Unresolved Cases:** Missing intermediate steps (e.g., `cut_openings`) might also affect success, but this trajectory rules out `resolve_door_positions` as the critical missing step.  
**Evidence:** In trajectory R07, `resolve_door_positions` was never called, and `door_positions` was absent from the inventory at publication. The rejected publication confirms the absence of the required output. This does not establish a universal rule but highlights a necessary condition in this instance.  
**Alternative Explanations:** Other steps (e.g., `cut_openings`, `extract_wall_axes`) might indirectly influence door positioning, but the direct dependency on `resolve_door_positions` is explicitly unmet here.
