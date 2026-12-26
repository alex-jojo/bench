---
name: dependency-fp08-r08
description: |
  Skill: Building Floor Slabs Requires Wall Network and Footprints
---

### Skill: Building Floor Slabs Requires Wall Network and Footprints  
**Supported Rule**: To produce `floor_slabs`, the tools `build_floor_slabs` must be applied after `wall_network` and `wall_footprints` are generated.  
**Applicability**: This rule applies when the target deliverable requires floor slabs for enclosed rooms, and the inventory includes wall network and footprints.  
**Unresolved Case**: The trajectory failed to include `trace_rooms`, which might identify room boundaries needed for floor slab placement. This suggests an alternative pathway where `trace_rooms` could precede `build_floor_slabs`, but the evidence does not confirm or deny this.  
**Cited Trajectory**: R08 (step 4: `publish` failed due to absence of `floor_slabs`).  
**Observation**: The workflow omitted `build_floor_slabs`, indicating it is a missing step. The existing outputs (`wall_network`, `wall_footprints`) are prerequisites, but their sufficiency for floor slab creation is untested.
