---
name: dependency-fp07-r07
description: |
  Skill: Resolving Door Positions Requires Wall Axes and Calibration
---

### Skill: Resolving Door Positions Requires Wall Axes and Calibration  
**Supported Rule**: To produce `door_positions`, the tool `resolve_door_positions` must be executed after calibrating fragments (`east_metric`, `west_metric`) and extracting wall axes (`wall_axes`).  
**Applicability**: Valid when `assembled_plan`, `wall_axes`, and calibrated sheets (`east_metric`, `west_metric`) are in the inventory.  
**Unresolved Case**: If `wall_axes` are absent, `resolve_door_positions` cannot proceed. The trajectory failed because this step was omitted.  
**Evidence**: Trajectory R07’s publication rejection confirms `door_positions` was missing. The available outputs included `wall_axes` but not `door_positions`, ruling out alternative derivations.  
**Caveat**: A single failure does not confirm `resolve_door_positions` is always required; other workflows might bypass it if door positions are inferred differently.
