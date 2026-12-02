---
name: dependency-fp05-r11
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Supported Rule**: To generate `door_positions`, the sequence `extract_wall_axes → split_intersections → weld_endpoints` must first create a `wall_network`, which is a prerequisite for `resolve_door_positions`.  
- **Applicability**: Valid in this instance (trajectory R11) where `door_positions` was successfully produced after completing the wall network.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Could `resolve_door_positions` operate independently of `wall_network` in other configurations?  
  - **Evidence Rules Out**: The trajectory explicitly requires `wall_network` as an input to `resolve_door_positions` (step 4 depends on outputs from steps 1–3).  
- **Alternative Explanations**: The workflow assumes pre-existing `assembled_plan` and calibration outputs (`east_metric`, `west_metric`) from the starting stock, which may vary in other instances.  

**Citation**: Trajectory R11 (steps 1–5) confirms this sequence produces valid `door_positions` without conflicts.
