---
name: dependency-fp12-r03
description: |
  Provisional Skill: Room Boundary Tracing with Door Position Resolution as a Prerequisite for Floor Slab Construction
---

### Provisional Skill: Room Boundary Tracing with Door Position Resolution as a Prerequisite for Floor Slab Construction

**Supported Rule:**  
To produce `floor_slabs`, the intermediate output `room_boundaries` must be generated via the `trace_rooms` tool. This is evidenced by the successful trajectory (R03) where `trace_rooms` was executed before `build_floor_slabs`, resulting in valid `floor_slabs` and task completion. The workflow now explicitly requires `resolve_door_positions` as a prerequisite to ensure wall network completeness before room boundary tracing.

**Applicability:**  
This rule applies to instances where the target deliverable is `floor_slabs` and the starting inventory includes an `assembled_plan` (to infer room enclosures). The workflow assumes that `room_boundaries` are required to define the spatial extents for slab construction, with `resolve_door_positions` ensuring wall network integrity.

**Unresolved Cases:**  
- **Calibration Dependency:** The trajectory did not use `calibrate_east_sheet`, `calibrate_west_sheet`, or `calibrate_mosaic`. While the starting stock includes `metric_mosaic`, the success of the task suggests calibration may not be mandatory here, but this remains untested.  
- **Alternative Paths:** The absence of `door_positions` or `walls_with_openings` implies that openings are not required for this task, but this could vary across instances.  

**Evidence-Ruled Out:**  
- Repeating `trace_rooms` or omitting it would fail, as the trajectory’s success depends on its execution before `build_floor_slabs`.  
- The use of `split_intersections` or `weld_endpoints` is unnecessary for this specific deliverable, as the task succeeded without them.  

**Caveat:**  
This rule is instance-specific. A single successful trajectory cannot confirm this as a universal requirement. Other workflows might involve different dependencies (e.g., wall solids or door positions).

## Workflow
1. [reuse skill: resolve-door-positions | when: wall network geometry is validated | provides: door positions for wall modifications]  
2. Validate wall network completeness via `weld_endpoints` and `split_intersections`.  
3. Use `trace_rooms` to calculate room boundaries.  
4. Execute `build_floor_slabs` using `room_boundaries` as input.  

## Constraints / Guardrails
- Requires valid wall network geometry and resolved door positions; fails if inputs are incomplete.  
- Single-use tool; cannot be repeated without voiding the workflow.
