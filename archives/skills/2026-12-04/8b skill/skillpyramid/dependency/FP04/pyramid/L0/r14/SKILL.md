---
name: dependency-fp04-r14
description: |
  Skill: Sequential Processing for Walls with Openings
---

### Skill: Sequential Processing for Walls with Openings  
**Supported Rules:**  
1. **Extrude walls** (`extrude_walls`) must precede **cutting openings** (`cut_openings`) to generate `walls_with_openings`.  
2. **Resolve door positions** (`resolve_door_positions`) is a required intermediate step to provide input for `cut_openings`.  
3. **Trace rooms** (`trace_rooms`) and other outputs like `room_boundaries` are not directly necessary for this deliverable but may be part of the broader workflow.  

**Applicability:**  
This sequence applies when the target is `walls_with_openings`, and the starting inventory lacks `door_positions`. The steps ensure wall solids are created, door positions are resolved, and openings are cut.  

**Unresolved Cases:**  
- Whether `trace_rooms` is mandatory for all instances (e.g., if room boundaries affect opening placement).  
- Alternative paths where `door_positions` might be derived from other tools (e.g., `split_intersections` or `wall_network`).  

**Evidence:**  
Trajectory R14 confirms that `extrude_walls` → `resolve_door_positions` → `cut_openings` successfully produces `walls_with_openings` without conflicts. Attempts to skip `resolve_door_positions` would fail due to missing inputs.  

**Caveat:**  
This example does not establish a universal rule; other workflows might involve different dependencies.
