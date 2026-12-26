---
name: dependency-fp11-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** When the deliverable requires `door_positions`, the tool `resolve_door_positions` must be executed **before** publication.  
**Applicability:** This rule applies to work orders where the target output is explicitly `door_positions` and the starting inventory lacks this output.  
**Unresolved Cases:**  
- The trajectory does not test whether `resolve_door_positions` is strictly necessary (e.g., could `door_positions` be inferred from `walls_with_openings` or other outputs?).  
- The rejection of publication in this case could stem from missing `door_positions`, but alternative explanations (e.g., incomplete inventory, tool failures) are not ruled out.  

### Observations:  
- **Evidence Rules Out:** The absence of `door_positions` in the final inventory directly caused the publication rejection (trajectory R15, step 4).  
- **Untested Possibility:** The tool `resolve_door_positions` was not used in this trajectory, leaving open whether it is indispensable for generating `door_positions`.  
- **Alternative Explanations:** The starting inventory lacked `wall_solids` or `cut_openings`, which might be prerequisites for `resolve_door_positions`, but this is not confirmed.  

### Citation:  
Trajectory R15 (FP11) demonstrates that missing `door_positions` leads to publication failure. The unexecuted `resolve_door_positions` step remains a critical gap in the workflow.
