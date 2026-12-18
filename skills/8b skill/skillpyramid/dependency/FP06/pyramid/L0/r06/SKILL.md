---
name: dependency-fp06-r06
description: |
  Skill: Resolving Door Positions Requires Explicit Tool Invocation
---

### Skill: Resolving Door Positions Requires Explicit Tool Invocation  
**Supported Rule**: To generate `door_positions`, the `resolve_door_positions` tool must be executed. This step is critical for fulfilling the target output of "Deliver the scheduled door positions in model coordinates."  

**Observations**:  
- The trajectory failed to produce `door_positions`, as it was not included in the final `available_outputs` list.  
- The `resolve_door_positions` tool, which explicitly produces `door_positions`, was never invoked in the sequence of actions.  
- The publication step failed due to the absence of the required output, confirming that `door_positions` was not generated.  

**Untested Possibility**:  
- Could alternative tools (e.g., `cut_openings`, `extrude_walls`) indirectly infer door positions? The evidence rules this out, as no such dependency is established in the recorded steps.  

**Applicability**:  
- This rule applies to instances requiring `door_positions` as a deliverable. It does not preclude scenarios where other workflows might achieve the same outcome, but this trajectory demonstrates the necessity of `resolve_door_positions` in the given context.  

**Trajectory Reference**:  
- **ID**: R06 (FP06)  
- **Key Step**: Missing invocation of `resolve_door_positions` leading to publication rejection.  

**Preserved Alternative**:  
- If `door_positions` were derived from prior outputs (e.g., `walls_with_openings`), this would require explicit validation. However, the current evidence does not support such a pathway.
