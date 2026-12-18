---
name: dependency-fp09-r11
description: |
  Provisional Skill: **Floor Slab Construction Sequence**
---

### Provisional Skill: **Floor Slab Construction Sequence**  
**Supported Rules**:  
1. **Dependence Chain**: Building floor slabs (`floor_slabs`) requires prior completion of `trace_rooms` to generate `room_boundaries`.  
   - Observed in trajectory R11: `trace_rooms` (step 5) produces `room_boundaries`, which is a direct input for `build_floor_slabs` (step 6).  
   - **Applicability**: Valid when `room_boundaries` is not pre-existing in starting_stock.  

2. **Preprocessing Hierarchy**:  
   - `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` is a required sequence to derive `room_boundaries`.  
   - **Applicability**: Mandatory when starting_stock lacks `room_boundaries` or `wall_network`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `wall_network` (from step 4) alone suffice for `trace_rooms` without `split_axes`?  
  - **Evidence**: Trajectory R11 uses `split_intersections` (step 3) before `weld_endpoints` (step 4), suggesting splitting axes is a prerequisite for welding.  
  - **Rule**: Splitting intersections is necessary to form a valid `wall_network` for room tracing.  

**Tested Exclusion**:  
- **Invalid Shortcut**: Directly using `assembled_plan` (from step 1) without axis processing (steps 2–4) fails to produce `room_boundaries`.  
  - **Evidence**: Trajectory R11’s success depends on the full chain, not skipping axis splitting or welding.  

**Caveat**: This sequence assumes starting_stock lacks `room_boundaries` or `wall_network`. If these outputs are pre-existing, steps 2–5 may be optional.  

**Citation**: Trajectory R11 (steps 1–7) confirms the chain’s validity but does not rule out alternative workflows in different contexts.
