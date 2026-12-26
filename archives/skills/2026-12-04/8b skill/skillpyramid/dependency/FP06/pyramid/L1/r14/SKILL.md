---
name: dependency-fp06-r14
description: |
  Provisional Skill: Floor-Plan Completion Sequence with Door Position Validation
---

### Provisional Skill: Floor-Plan Completion Sequence  
**Supported Rules:**  
1. **Wall Network Foundation:** `weld_endpoints` must precede wall construction to ensure coincident endpoints are joined, creating a valid `wall_network` (observed in step 1).  
2. **Wall Extrusion Dependency:** `extrude_walls` requires `wall_solids` (produced by `build_wall_footprints` in step 2) to generate full-height walls.  
3. **Door Integration:** `cut_openings` depends on both `walls_with_openings` (from `resolve_door_positions` in step 4) and `wall_solids` (step 3).  
4. **Room Boundaries:** `trace_rooms` must occur after `walls_with_openings` (step 6) to define enclosed spaces.  
5. **Final Assembly:** `publish` requires all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) to be present (step 8).  

**Applicability:** Valid for instances with starting_stock including `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_solids`.  

**Unresolved Cases:**  
- Alternative orderings (e.g., `trace_rooms` before `cut_openings`) may exist but were not tested in this trajectory.  
- The role of `metric_mosaic` and `calibrate_*` tools remains unexplored in this instance.  

**Cited Evidence:** Trajectory R14 (steps 1–8) demonstrates a successful path to `complete_model` without irreversible failures.

## Workflow
1. Execute `weld_endpoints` to create `wall_network`.  
2. Run `build_wall_footprints` to generate `wall_solids`.  
3. [reuse skill: validate-door-prerequisites | when: resolve_door_positions is required | provides: door_positions]  
4. Use `door_positions` with `wall_solids` to execute `cut_openings` and produce `walls_with_openings`.  
5. Perform `trace_rooms` after `walls_with_openings` to define `room_boundaries`.  
6. Construct `floor_slabs` using `build_floor_slabs`.  
7. Ensure all artifacts (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are available.  
8. Execute `publish` to finalize the model.  

## Inputs / Expected Context
- `assembled_plan` (produced by `stitch_sheets`)  
- `metric_mosaic` (produced by `calibrate_mosaic`)  
- `source_sheets` (starting_stock)  
- `split_axes` (produced by `split_intersections`)  
- `wall_axes` (produced by `extract_wall_axes`)  
- `wall_solids` (produced by `extrude_walls`)  

## Constraints / Guardrails
- Fails if `wall_solids` or `assembled_plan` is missing during prerequisite validation.  
- Cannot proceed without `wall_network` or `wall_solids` for door integration.  
- `publish` requires all artifacts to be present in the inventory.

## Verification
Confirm `door_positions` is generated only after `validate-door-prerequisites` confirms `wall_solids` and `assembled_plan` are available.

## Output
`door_positions` with guaranteed dependencies met, enabling subsequent wall and room operations.
