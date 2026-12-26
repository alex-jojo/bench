---
name: dependency-fp03-r15
description: |
  Skill: Resolve Door Positions Before Publication
---

### Skill: Resolve Door Positions Before Publication  
**Supported Rule**: To fulfill the target of delivering door positions in model coordinates, the `resolve_door_positions` tool must be executed prior to using the `publish` tool. This step generates the required `door_positions` output, which is absent in the trajectory leading to the publication rejection.  

**Applicability**:  
- **Required**: The `resolve_door_positions` tool is necessary when the deliverable depends on locating openings in model coordinates.  
- **Evidence**: In trajectory R15, the absence of `door_positions` in the inventory at the time of `publish` caused the rejection. The `resolve_door_positions` tool is the only listed tool that produces this output.  

**Unresolved Cases**:  
- **Alternative Explanation**: If `door_positions` could be inferred from other outputs (e.g., `walls_with_openings`), this step might be redundant. However, the tools listed do not include such a dependency.  
- **Untested Possibility**: If the `assembled_plan` or `wall_network` implicitly contains door positions, the `resolve_door_positions` step might be unnecessary. This remains unverified in the provided context.  

**Caveat**: This rule is derived from a single instance and does not establish a universal requirement. Other workflows may vary based on available tools or intermediate outputs.
