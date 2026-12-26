---
name: dependency-fp03-r11
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rule:**  
To deliver `door_positions` in model coordinates, the following sequence is required:  
1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
4. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network available | provides: room_boundaries]  
5. **Resolve door positions** (`resolve_door_positions`) using the processed geometry.  

**Applicability:**  
- **Starting prerequisites:** `assembled_plan`, `east_metric`, `west_metric` (supplied in starting_stock).  
- **Inventory requirements:** All intermediate outputs (`wall_axes`, `split_axes`, `wall_network`, `room_boundaries`) must be confirmed before invoking `resolve_door_positions`.  

**Unresolved Cases:**  
- **Untested possibility:** Could `resolve_door_positions` bypass earlier steps (e.g., use raw `assembled_plan` directly)?  
- **Ruled out:** No evidence supports skipping `extract_wall_axes` or `weld_endpoints` for this task.  

**Observations from Trajectory R11:**  
- All steps earned rewards, confirming their necessity for this instance.  
- `publish` succeeded only after `door_positions` was confirmed in inventory.  

**Alternative Explanations Preserved:**  
- Other workflows (e.g., using `calibrate_mosaic` first) are not excluded by this evidence.
