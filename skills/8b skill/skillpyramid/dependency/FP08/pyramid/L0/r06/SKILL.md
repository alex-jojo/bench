---
name: dependency-fp08-r06
description: |
  Skill: Wall Openings Workflow
---

### Skill: Wall Openings Workflow  
**Supported Rule**: After generating a wall network (`wall_network`), resolve door positions (`resolve_door_positions`) to locate openings, then cut openings in wall solids using `cut_openings` to produce `walls_with_openings`.  
**Applicability**: This sequence is required when the target deliverable is `walls_with_openings` and the inventory includes `wall_network`.  
**Unresolved Case**: If `resolve_door_positions` fails or is missing, alternative steps (e.g., manual opening placement) may be needed, but this trajectory rules out tracing rooms (`trace_rooms`) as a valid predecessor to `cut_openings`.  
**Cited Evidence**:  
- Trajectory `R06` failed at `trace_rooms`, which was unnecessary for the target output.  
- `cut_openings` was never executed, implying the workflow diverged from the required sequence.  
- `wall_network` was present, suggesting the correct path would proceed to `resolve_door_positions` instead of `trace_rooms`.  

**Alternative Explanation**: If `resolve_door_positions` is unavailable, the task might require external data to define openings, but this instance’s feedback confirms `trace_rooms` is invalid for the deliverable.
