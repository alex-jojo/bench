---
name: dependency-fp10-r15
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To satisfy the deliverable "floor_slabs," the `build_floor_slabs` tool must be executed **after** `extrude_walls` and **before** `publish`.  
- **Applicability**: This rule applies when the starting inventory lacks `floor_slabs` and the target requires them (e.g., "Deliver the floor slab for every enclosed room").  
- **Observations**:  
  - Trajectory `R15` failed because `floor_slabs` were absent from the inventory at submission.  
  - The sequence `trace_rooms → build_wall_footprints → extrude_walls` was completed, but `build_floor_slabs` was omitted.  
  - The `publish` tool explicitly requires `floor_slabs` as a prerequisite (implied by the rejection).  
- **Untested Possibility**: Could other tools (e.g., `calibrate_mosaic`) indirectly generate `floor_slabs`?  
  - **Evidence Rules Out**: No tool other than `build_floor_slabs` produces `floor_slabs` (per the tools list).  
- **Alternative Explanation**: If `floor_slabs` were already in the starting stock, this rule would not apply. However, the starting stock explicitly excludes `floor_slabs`.  

**Caveat**: A single trajectory cannot confirm this rule universally; further testing is required to validate edge cases (e.g., pre-existing `floor_slabs`).
