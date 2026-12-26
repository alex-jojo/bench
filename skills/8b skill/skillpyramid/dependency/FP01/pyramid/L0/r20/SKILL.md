---
name: dependency-fp01-r20
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** To produce `floor_slabs`, first create a wall network via `weld_endpoints`, then trace rooms with `trace_rooms`, and finally execute `build_floor_slabs`.  

**Applicability:**  
This sequence is valid when the starting inventory includes `wall_axes`, `split_axes`, and `assembled_plan`, and the target requires `floor_slabs`. The trajectory confirms this workflow succeeds in the given instance (trajectory R20).  

**Supported Observations:**  
- `weld_endpoints` (step 1) generates `wall_network`, which is a prerequisite for `trace_rooms` (step 2).  
- `trace_rooms` (step 2) produces `room_boundaries`, directly enabling `build_floor_slabs` (step 3).  
- `build_floor_slabs` (step 3) completes the required output, validated by the publication acceptance (step 4).  

**Unresolved Cases:**  
- Alternative methods to derive room boundaries (e.g., using `wall_solids` or `door_positions`) are untested here.  
- If `wall_network` is absent, `trace_rooms` might fail, but this case assumes the workflow is valid for the given inputs.  

**Caveat:**  
This rule applies to the specific conditions of trajectory R20. Variations in starting stock (e.g., missing `split_axes`) may necessitate different steps.
