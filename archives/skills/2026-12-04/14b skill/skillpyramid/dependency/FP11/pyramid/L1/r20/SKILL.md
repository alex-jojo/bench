---
name: dependency-fp11-r20
description: |
  Provisional Skill: Room Floor Slab Generation Workflow
---

### Provisional Skill: Room Floor Slab Generation Workflow

**Supported Rules**  
1. **Room Boundary Dependency**: To generate `floor_slabs`, the system must first derive `room_boundaries` via `generate-room-boundaries`. This requires a complete `wall_network` (produced by `weld_endpoints`), which in turn depends on `split_axes` from `split_intersections`.  
   - *Applicability*: When starting stock includes `wall_axes` but not `room_boundaries`, this sequence is required.  
   - *Observation*: Trajectory R20 successfully used this chain (`split_intersections → weld_endpoints → trace_rooms → build_floor_slabs`).  

2. **Assembled Plan Utilization**: The presence of `assembled_plan` in starting stock (from `stitch_sheets`) enables direct use of `wall_axes` without recalibrating fragments (`calibrate_east_sheet`/`calibrate_west_sheet`).  
   - *Observation*: Trajectory R20 omitted calibration steps, relying on pre-assembled metrics.  

**Untested Possibilities**  
- **Alternative Path**: Could `trace_rooms` bypass `weld_endpoints` if `wall_network` is inferred from `wall_axes` directly? (Evidence rules out this possibility in R20, but other trajectories may vary.)  
- **Redundant Steps**: Is `split_intersections` necessary if `wall_axes` already represents non-intersecting lines? (R20’s success implies it is required here.)  

**Unresolved Cases**  
- No evidence confirms whether `build_floor_slabs` requires `room_boundaries` or if it could use `wall_footprints` instead.  
- The role of `source_sheets` in starting stock remains unexplored in this instance.  

**Cited Trajectory**  
- R20: Confirmed workflow `split_intersections → weld_endpoints → trace_rooms → build_floor_slabs` with success.

## Workflow
1. [reuse skill: generate-room-boundaries | when: wall_axes available | provides: room_boundaries]
2. Build room floor slabs using `build_floor_slabs` with derived `room_boundaries`

## Verification
Confirm `floor_slabs` exists in inventory after execution

## Constraints / Guardrails
- Requires valid wall geometry in `assembled_plan`
- Fails if wall network is incomplete or self-intersecting
- Cannot proceed without `room_boundaries` output
- Depends on `assembled_plan` for wall_axes derivation

## Output
`floor_slabs` containing room floor slab definitions
