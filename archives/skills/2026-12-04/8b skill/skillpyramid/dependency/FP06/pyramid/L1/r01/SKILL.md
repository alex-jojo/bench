---
name: dependency-fp06-r01
description: |
  Skill: Resolving Door Positions Requires Assembled Plan and Wall Network with Reused Dependency
---

### Skill: Resolving Door Positions Requires Assembled Plan and Wall Network  
**Supported Rule**:  
To generate `door_positions`, the tools `assembled_plan` (from `stitch_sheets`) and `wall_network` (from `weld_endpoints`) must be available. This is confirmed by trajectory **R01**, where `resolve_door_positions` succeeded after `assembled_plan`, `split_axes`, `wall_axes`, and `wall_network` were in the inventory.  

**Observations**:  
- The sequence in **R01** validates that `resolve_door_positions` depends on prior steps extracting axes (`extract_wall_axes`), splitting intersections (`split_intersections`), and welding endpoints (`weld_endpoints`).  
- The final `publish` action accepted `door_positions`, confirming its correctness under these conditions.  

**Untested Possibility**:  
If `assembled_plan` or `wall_network` were missing, `resolve_door_positions` might fail. However, this case does not rule out alternative paths (e.g., using `wall_solids` directly), as the trajectory only demonstrates one valid workflow.  

**Applicability**:  
This rule applies when the target is `door_positions` and the inventory includes `assembled_plan` and `wall_network`. It does not apply to cases requiring different outputs (e.g., `walls_with_openings`).  

**Citation**:  
Trajectory **R01** (steps 1–6) confirms the dependency chain leading to successful `door_positions` generation.

## Workflow
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan required | provides: validated prerequisites]  
2. Execute `resolve_door_positions` to generate `door_positions`.
