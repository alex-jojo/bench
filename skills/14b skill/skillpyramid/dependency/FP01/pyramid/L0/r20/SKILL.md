---
name: dependency-fp01-r20
description: |
  Provisional Skill: Room Floor Slab Workflow
---

### Provisional Skill: Room Floor Slab Workflow  
**Rule Supported:** To deliver floor slabs for enclosed rooms, first weld wall endpoints into a network (`weld_endpoints`), then trace room boundaries (`trace_rooms`), and finally build floor slabs (`build_floor_slabs`). This sequence was successful in **trajectory R20**, where `wall_network` (from `weld_endpoints`) and `room_boundaries` (from `trace_rooms`) were prerequisites for `build_floor_slabs`.  

**Applicability:**  
- **Required Inputs:** Starting stock must include `assembled_plan`, `split_axes`, and `wall_axes` (as in R20).  
- **Order Dependency:** `weld_endpoints` → `trace_rooms` → `build_floor_slabs` ensures room boundaries are defined before slab generation.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `trace_rooms` bypass `weld_endpoints` if `wall_network` is inferred from `split_axes` or `assembled_plan`? (Not ruled out by this trajectory.)  
- **Alternative Paths:** No evidence confirms whether `build_floor_slabs` could directly use `room_boundaries` without prior `weld_endpoints`.  

**Evidence from R20:**  
- `weld_endpoints` produced `wall_network` (needed for room boundary inference).  
- `trace_rooms` generated `room_boundaries` (direct input for `build_floor_slabs`).  
- Submission succeeded after `build_floor_slabs` confirmed `floor_slabs` in inventory.  

**Note:** This rule applies to this instance but may not generalize to cases requiring different preprocessing (e.g., missing `split_axes` or `assembled_plan`).
