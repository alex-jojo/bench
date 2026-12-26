---
name: dependency-fp04-r02
description: |
  Skill: **Cut Openings After Resolving Door Positions**
---

### Skill: **Cut Openings After Resolving Door Positions**  
**Applicability**: When the target deliverable requires `walls_with_openings`, ensure `resolve_door_positions` is completed before invoking `cut_openings`.  

**Observations**:  
- The trajectory failed to produce `walls_with_openings` (required output) despite completing `resolve_door_positions` (step 7).  
- The missing step `cut_openings` (which produces `walls_with_openings`) was never executed, leading to publication rejection (step 8).  
- The inventory at step 7 included `wall_solids` (prerequisite for `cut_openings`), but the tool was not applied.  

**Untested Possibility**:  
- Could alternative tools (e.g., `build_wall_footprints`, `extrude_walls`) implicitly handle openings?  
**Evidence Rules Out**:  
- The required output `walls_with_openings` is exclusively produced by `cut_openings`, as confirmed by tool definitions. No other tool generates this artifact.  

**Alternative Explanations**:  
- The sequence might require additional steps (e.g., calibrating sheets or tracing rooms) to validate door positions, but the trajectory’s failure isolates `cut_openings` as the critical missing operation.  

**Rule**:  
If `resolve_door_positions` is completed and `wall_solids` exist, execute `cut_openings` to generate `walls_with_openings`. This step is mandatory for the deliverable and cannot be inferred from prior operations.  

**Citation**: Trajectory `R02` (FP04) demonstrates the necessity of `cut_openings` for success, as its absence directly caused publication rejection.
