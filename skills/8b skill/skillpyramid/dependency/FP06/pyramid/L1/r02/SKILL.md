---
name: dependency-fp06-r02
description: |
  Provisional Skill: Floor Slab Construction Dependency Chain with Door Position Validation
---

### Provisional Skill: Floor Slab Construction Dependency Chain with Door Position Validation  
**Supported Rule:**  
To produce `floor_slabs`, the sequence `extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → trace_rooms → build_floor_slabs` must be executed in order. This chain ensures wall networks are resolved, rooms are identified, and floor slabs are generated for enclosed spaces.  

**Applicability:**  
Valid for instances where `assembled_plan`, `metric_mosaic`, and `source_sheets` are in the starting stock. The trajectory confirms this sequence works for `FP06` without conflicts.  

**Unresolved Cases:**  
- **Alternative orderings:** Could `trace_rooms` be performed earlier? The trajectory shows `trace_rooms` (step 5) precedes `build_floor_slabs` (step 6), but the evidence does not rule out parallel paths (e.g., `trace_rooms` after `build_wall_footprints`).  
- **Missing inputs:** If `room_boundaries` were absent, `build_floor_slabs` would fail. However, this trajectory assumes `trace_rooms` is always required.  

**Evidence:**  
Trajectory `R02` (success) confirms the chain produces `floor_slabs` with no irreversible failures. Earlier steps (e.g., `split_intersections`, `weld_endpoints`) are critical for forming `wall_network`, which is a prerequisite for `build_wall_footprints` and subsequent room tracing.  

**Testable Possibility:**  
If `trace_rooms` is skipped, would `build_floor_slabs` still succeed? The evidence does not address this, so it remains untested.

## Workflow
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan are required | provides: door_positions]  
2. Confirm `wall_solids` exists via `extrude_walls`.  
3. Confirm `assembled_plan` exists via `stitch_sheets`.  
4. Execute `extract_wall_axes` to generate `wall_axes`.  
5. Execute `split_intersections` to split axes at crossings.  
6. Execute `weld_endpoints` to join coincident endpoints into a wall network.  
7. Execute `build_wall_footprints` to construct wall footprints.  
8. Execute `trace_rooms` to identify room boundaries.  
9. Execute `build_floor_slabs` to generate floor slabs for enclosed spaces.  

## Verification
Check that `door_positions` is produced only after both prerequisites are confirmed. Validate that `floor_slabs` is generated only after the full chain completes.  

## Constraints / Guardrails
- Fails if `wall_solids` or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  
- Fails if `room_boundaries` are absent during `build_floor_slabs`.
