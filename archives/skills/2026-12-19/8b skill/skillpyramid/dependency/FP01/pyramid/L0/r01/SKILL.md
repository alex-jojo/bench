---
name: dependency-fp01-r01
description: |
  Skill: Resolving Door Positions Requires a Valid Wall Network
---

### Skill: Resolving Door Positions Requires a Valid Wall Network  
**Supported Rule**:  
To produce `door_positions`, the `resolve_door_positions` tool requires the intermediate output `wall_network`. This dependency is confirmed by trajectory **R01**, where `wall_network` was generated via `weld_endpoints` (step 5) after prior steps (stitching sheets, extracting axes, splitting intersections). The successful publication of `door_positions` (step 6) directly depends on `wall_network` being available in the inventory.  

**Applicability**:  
This rule applies to work orders where `door_positions` is the target output and the `resolve_door_positions` tool is used. It assumes the presence of calibrated sheets (`east_metric`, `west_metric`) and an assembled plan (`assembled_plan`).  

**Unresolved Cases**:  
- **Alternative Path**: Could `door_positions` be generated without `wall_network` in other contexts? The evidence from R01 does not rule this out, as the trajectory only demonstrates one valid sequence.  
- **Missing Inputs**: If `wall_network` is absent, `resolve_door_positions` fails (as seen in R01’s step 6, where `wall_network` was critical).  

**Caveat**:  
This rule is provisional and derived from R01’s success. It does not establish a universal dependency but reflects the observed workflow for this instance.
