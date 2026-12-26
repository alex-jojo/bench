---
name: dependency-fp10-r14
description: |
  Provisional Skill: Floor-Plan Model Assembly
---

### Provisional Skill: Floor-Plan Model Assembly

**Supported Rules**  
1. **Trace Rooms First**: `trace_rooms` must precede floor slab construction (`build_floor_slabs`) to define room boundaries. Observed in trajectory R14, where `room_boundaries` were generated before `floor_slabs`.  
2. **Wall Workflow Sequence**:  
   - `build_wall_footprints` → `extrude_walls` → `cut_openings` is required to produce `walls_with_openings`. Confirmed in R14: `wall_footprints` → `wall_solids` → `walls_with_openings` were sequentially generated.  
3. **Publication Dependency**: `publish` requires `floor_slabs` and `walls_with_openings` in inventory. R14 succeeded after both were confirmed.  

**Applicability**  
- Starting stock must include `assembled_plan` and `wall_axes` (as in R14).  
- Avoid redundant steps like `calibrate_east_sheet`/`calibrate_west_sheet` if `metric_mosaic` is already present.  

**Unresolved Cases**  
- **Untested Possibility**: Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is pre-existing? Not ruled out here.  
- **Alternative Paths**: Reordering `trace_rooms` after `extrude_walls` might work if room boundaries depend on wall geometry, but this was untested in R14.  

**Citations**  
- Trajectory R14: Steps 1–6 confirmed dependencies.  
- Observations: `room_boundaries` enabled `floor_slabs`; `walls_with_openings` were required for `publish`.  

**Note**: This skill applies to instances with pre-assembled plans and door positions. Other configurations may require calibration or intersection-splitting steps.

# Floor-Plan Model Assembly with Reused Wall Network Preparation

## Purpose
Assemble a floor-plan model by leveraging a reusable wall network and door position preparation workflow, then generate room boundaries, floor slabs, and wall geometries.

## When to Use
When assembling a floor-plan model with pre-assembled plans and wall axes, and requiring wall network and door position data as prerequisites for room detection and wall operations.

## Inputs / Expected Context
- `assembled_plan` (from starting_stock or `stitch_sheets`)
- `wall_axes` (from `extract_wall_axes` or starting_stock)

## Workflow
1. [reuse skill: wall-network-and-door-position-preparation | when: generating wall network and door positions | provides: wall_network, door_positions]
2. **Trace Rooms**: Use `trace_rooms` to identify enclosed rooms and their boundaries. This must precede floor slab construction.
3. **Build Floor Slabs**: Use `build_floor_slabs` to generate floor slabs based on the traced room boundaries.
4. **Construct Wall Footprints**: Use `build_wall_footprints` to create wall footprints.
5. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids from the footprints.
6. **Cut Openings**: Use `cut_openings` to create scheduled openings in the wall solids, producing `walls_with_openings`.

## Verification
- Confirm that `room_boundaries`, `floor_slabs`, and `walls_with_openings` are present in the confirmed inventory.
- Ensure that `wall_network` and `door_positions` were successfully generated via the reused skill.

## Constraints / Guardrails
- The wall network and door position preparation must be completed before `trace_rooms` or wall operations.
- Steps must be executed in sequence; reordering voids the candidate.
- Single-use operations; repeating steps voids the only candidate.
- Requires `assembled_plan` and `wall_axes` as prerequisites.

## Output
- `floor_slabs` (room-specific floor slabs)
- `walls_with_openings` (wall solids with scheduled openings)
- `room_boundaries` (enclosed room definitions)
