---
name: dependency-fp01-r13
description: |
  **Skill:**
---

**Skill:**  
The required output `door_positions` is not produced in the trajectory, as the `resolve_door_positions` tool is never invoked. The available outputs include `wall_network`, `wall_footprints`, and other intermediate artifacts, but `door_positions` remains ungenerated.  

**Supported Rules:**  
1. **Tool Specificity:** The `resolve_door_positions` tool is the only method to produce `door_positions` (no alternative tools in the provided list achieve this).  
2. **Publication Dependency:** `publish` is only valid when all required outputs (including `door_positions`) are in the confirmed inventory.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `door_positions` be inferred from existing outputs like `wall_axes` or `wall_network` without explicitly calling `resolve_door_positions`? The evidence does not confirm or rule this out.  
- **Alternative Explanation:** The trajectory may have omitted `resolve_door_positions` due to a procedural oversight, not a rule violation.  

**Trajectory ID:** R13  
**Observation:** `publish` was rejected because `door_positions` was missing, confirming that `resolve_door_positions` must be executed to meet the target.
