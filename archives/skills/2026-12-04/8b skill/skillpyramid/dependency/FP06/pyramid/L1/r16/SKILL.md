---
name: dependency-fp06-r16
description: |
  Skill: Floor-Plan Completion Workflow with Door Position Dependency
---

### Skill: Floor-Plan Completion Workflow  
**Supported Rules**:  
1. **Extrude Walls First**: `extrude_walls` must precede `cut_openings` and `trace_rooms` to generate `wall_solids`, which are prerequisites for openings and room boundaries.  
2. **Door Position Resolution**: `resolve_door_positions` must occur before `cut_openings` to define openings in model coordinates.  
3. **Room Boundaries Dependency**: `trace_rooms` requires `wall_network` (from `weld_endpoints`) and `wall_solids` to identify enclosed spaces.  
4. **Floor Slabs Final Step**: `build_floor_slabs` depends on `room_boundaries` and must be executed before `publish` to finalize the model.  

**Applicability**:  
- Valid for cases where `starting_stock` includes `assembled_plan`, `metric_mosaic`, `wall_network`, and `wall_footprints`.  
- Requires `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) to proceed.  

**Unresolved Cases**:  
- **Alternative Order**: Could `split_intersections` or `calibrate_east_sheet` interfere with earlier steps? The evidence does not rule this out, as these tools are not used in the trajectory.  
- **Missing Calibration**: The `metric_mosaic` from `calibrate_mosaic` is in `starting_stock`, but its role in the workflow is untested here.  

**Citations**:  
- Trajectory `R16` confirms the sequence `extrude_walls → resolve_door_positions → cut_openings → trace_rooms → build_floor_slabs → publish` produces a valid `complete_model`.  
- No irreversible failures or voided candidates in the steps, supporting the workflow’s viability.  

**Limitation**: This example does not establish a universal rule; other workflows might exist depending on starting inventory or task constraints.

## Workflow
1. Confirm `wall_solids` exists via `extrude_walls`.  
2. [reuse skill: validate-door-prerequisites | when: resolve_door_positions | provides: door_positions]  
3. Cut scheduled openings in walls using `cut_openings`.  
4. Trace enclosed rooms with `trace_rooms` using `wall_network` and `wall_solids`.  
5. Build floor slabs with `build_floor_slabs` after room boundaries are defined.  
6. Publish the final model with `publish`.

## Verification
Check that `door_positions` is produced only after both prerequisites are confirmed via `validate-door-prerequisites`, and that all subsequent steps follow logically from prior outputs.

## Constraints / Guardrails
- Fails if `wall_solids` or `assembled_plan` is missing during dependency validation (handled by `validate-door-prerequisites`).  
- Cannot be used independently without prerequisite tools like `extrude_walls` or `stitch_sheets`.  
- Assumes `wall_network` and `room_boundaries` are already resolved before `build_floor_slabs`.
