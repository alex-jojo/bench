---
name: dependency-fp10-r10
description: |
  Provisional Skill: Floor-Plan Model Assembly Sequence with Extrude-and-Cut Reuse
---

### Provisional Skill: Floor-Plan Model Assembly Sequence with Extrude-and-Cut Reuse  
**Supported Rules:**  
1. **Door Position Resolution First:** `resolve_door_positions` must precede `cut_openings` to locate openings in model coordinates.  
2. **Room Boundaries Define Scope:** `trace_rooms` generates `room_boundaries`, which is a prerequisite for `build_floor_slabs` to create floor slabs aligned with enclosed spaces.  
3. **Wall Network to Solids:** `weld_endpoints` (implicit via `wall_network`) and `extrude_walls` are required to produce `wall_solids`, which are then modified by `cut_openings` to include door openings.  
4. **Calibration Dependency:** `metric_mosaic` (from `assembled_plan` and `source_sheets`) is a foundational output for subsequent steps, ensuring geometric consistency.  

**Applicability:**  
This sequence applies when starting stock includes `assembled_plan`, `split_axes`, `wall_axes`, `wall_network`, and `metric_mosaic`. The workflow assumes wall footprints and room boundaries are already derived from the plan.  

**Unresolved Cases:**  
- **Alternative Order for Walls:** Could `build_wall_footprints` be deferred if wall axes are derived from `split_axes`? The evidence does not rule this out, as `wall_footprints` is explicitly used in `extrude_walls`.  
- **Floor Slabs Dependency:** `build_floor_slabs` requires `room_boundaries`, but the trajectory assumes this is already available from `trace_rooms`. If `room_boundaries` were missing, `build_floor_slabs` would fail.  

**Cited Trajectory:**  
- **R10** demonstrates the sequence from `resolve_door_positions` to `publish`, with all intermediate outputs validated in `available_outputs`. The terminal `publication_accepted` confirms the workflow’s efficacy under these conditions.  

**Note:** This skill is context-specific to the instance’s starting stock and cannot generalize to scenarios lacking `assembled_plan` or `metric_mosaic`.

## Workflow
1. **Resolve Door Positions**: Use `resolve_door_positions` to determine door locations.  
2. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries.  
3. **Build Floor Slabs**: Apply `build_floor_slabs` using `room_boundaries` for slab alignment.  
4. **Extrude and Cut Walls**: [reuse skill: extrude_and_cut | when: wall_footprints and door_positions are available | provides: walls_with_openings]  
5. **Calibrate Mosaic**: Use `calibrate_mosaic` with `assembled_plan` and `metric_mosaic` for geometric consistency.  
6. **Publish**: Finalize with `publish` once all artifacts are validated.  

## Verification
Confirm `walls_with_openings` is generated via the `extrude_and_cut` reuse, and `metric_mosaic` is validated before submission. Ensure `walls_with_openings` appears in `available_outputs` prior to publication.

## Constraints / Guardrails
- **Mandatory Order**: `resolve_door_positions` must precede wall extrusion.  
- **Dependency Chain**: `extrude_and_cut` requires `wall_footprints` and `door_positions` as inputs.  
- **No Redundancy**: Excludes unnecessary steps like `split_intersections` or `weld_endpoints`.  
- **Calibration Requirement**: `metric_mosaic` is mandatory for final validation.
