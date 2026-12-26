---
name: dependency-fp07-r15
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Supported Rule**: If `wall_solids` are present in the inventory, `build_floor_slabs` must be executed prior to submission to fulfill the target deliverable `floor_slabs`.  
**Applicability**: Valid when the workflow includes `extrude_walls` (producing `wall_solids`) but lacks `build_floor_slabs` in the sequence.  
**Observations**:  
- Trajectory R15 failed because `floor_slabs` were never generated, despite `wall_solids` being created (step 7).  
- The `publish` step (step 8) was executed without `build_floor_slabs`, confirming the missing dependency.  
**Unresolved Case**: If `floor_slabs` could be derived from alternative outputs (e.g., `wall_solids` via implicit conversion), this rule would not apply. However, the toolset explicitly requires `build_floor_slabs` to produce `floor_slabs`.  
**Citation**: Trajectory R15 (steps 1–8) demonstrates that `build_floor_slabs` was omitted, leading to publication rejection.
