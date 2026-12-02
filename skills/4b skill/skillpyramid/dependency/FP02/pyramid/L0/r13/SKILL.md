---
name: dependency-fp02-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The recorded conditions establish that the required output `door_positions` was not generated, leading to the rejection of the publication. The trajectory includes steps for `weld_endpoints`, `build_wall_footprints`, and `extrude_walls`, but **`resolve_door_positions`** was omitted, which is the only tool producing `door_positions`. This untested possibility (alternative pathway to generate door positions) is ruled out by the tools' definitions, as no other tool produces `door_positions`.  

**Supported Rules:**  
- **Publication failure** occurs when `door_positions` is missing (per the target's requirement).  
- **Single-use processing** applies to all tools; reusing completed steps (e.g., `weld_endpoints`) is invalid.  
- **Required outputs** must be explicitly generated via valid tools (e.g., `resolve_door_positions` is the sole producer of `door_positions`).  

**Unresolved Cases:**  
- The trajectory did not include `resolve_door_positions`, but alternative methods (e.g., inferred from `wall_solids` or `split_axes`) are not specified in the tools.  
- The rejection of publication could also result from missing non-`door_positions` artifacts, though the target explicitly requires only `door_positions`.  

**Citations:**  
- Trajectory ID: `R13`  
- Observation: `publish` failed with `publication_rejected` after `door_positions` was unproduced.  
- Tool dependency: `resolve_door_positions` is the only tool producing `door_positions`.
