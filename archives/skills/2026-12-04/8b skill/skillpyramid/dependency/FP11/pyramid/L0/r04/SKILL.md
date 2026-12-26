---
name: dependency-fp11-r04
description: |
  Skill: Cutting Openings Requires Resolved Door Positions
---

### Skill: Cutting Openings Requires Resolved Door Positions  
**Supported Rules**:  
1. **Prerequisite Order**: `resolve_door_positions` must precede `cut_openings` to generate `walls_with_openings`.  
   - Observed in trajectory R04: `resolve_door_positions` (step 5) was executed, but `cut_openings` was omitted, leaving `walls_with_openings` unproduced.  
   - **Outcome**: Publication failed due to missing `walls_with_openings` (step 6).  

2. **Tool-Specific Dependency**: `cut_openings` requires `door_positions` as input.  
   - `resolve_door_positions` produces `door_positions`, which is a prerequisite for `cut_openings`.  

**Unresolved Cases**:  
- **Alternative Explanation**: Could `door_positions` from step 5 have been reused without explicitly calling `cut_openings`?  
  - **Evidence Rules Out**: The trajectory’s final inventory lacked `walls_with_openings`, confirming `cut_openings` was not executed.  

**Applicability**: This rule applies when the target output is `walls_with_openings` and `door_positions` exists. If `cut_openings` is skipped, the deliverable remains incomplete.  

**Trajectory ID**: R04  
**Observation**: Publication rejection confirmed missing `walls_with_openings`, validating the necessity of `cut_openings` after `resolve_door_positions`.
