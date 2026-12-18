---
name: dependency-fp12-r20
description: |
  Constructs a complete model with door openings by reusing door position resolution
---

### Skill: Constructing a Complete Model with Door Openings  
**Supported Rules**:  
1. **Wall Preparation Sequence**: To produce `walls_with_openings`, the workflow requires:  
   - `extrude_walls` (to generate `wall_solids`)  
   - [reuse skill: resolve-door-positions | when: door positions needed | provides: door positions]  
   - `cut_openings` (to apply openings to walls).  
   This sequence is validated by trajectory **R20**, where these steps were executed in order without conflicts.  

2. **Final Assembly Dependency**: The `publish` tool requires `walls_with_openings`, `floor_slabs`, and `assembled_plan` to be present in the inventory. Trajectory **R20** confirms this, as the final `publish` step succeeded only after all three outputs were available.  

**Unresolved Cases**:  
- **Alternative Order of Operations**: While the trajectory shows `extrude_walls` preceding `resolve_door_positions`, the rules do not explicitly mandate this order. Other sequences (e.g., resolving door positions first) might be valid but were not tested in this instance.  
- **Role of `assembled_plan`**: The starting stock already included `assembled_plan`, so its presence was not contingent on prior steps. However, its integration with `walls_with_openings` and `floor_slabs` for the final model remains an untested hypothesis.  

**Evidence Rules Out**:  
- **Redundant Steps**: Tools like `calibrate_east_sheet` or `trace_rooms` were not used in the successful trajectory, indicating they are unnecessary for this specific deliverable.  
- **Missing Intermediate Outputs**: The workflow does not require `split_axes` or `wall_network` for the final model, as they were already present in the starting stock.  

**Applicability**: This skill applies to instances where the starting stock includes `assembled_plan`, `floor_slabs`, and `wall_footprints`, and the target deliverable is a complete model with door openings.
