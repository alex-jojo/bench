---
name: dependency-fp02-r05
description: |
  Provisional Skill: Floor Slab Generation for Enclosed Rooms with Reused Wall-Opening Sequence
---

### Provisional Skill: Floor Slab Generation for Enclosed Rooms with Reused Wall-Opening Sequence  
**Rule**: To deliver floor slabs for enclosed rooms, process `weld_endpoints` → `trace_rooms` → `build_floor_slabs` in sequence if starting_stock includes `assembled_plan`, `split_axes`, and `wall_axes`.  

**Observations from R05**:  
- `weld_endpoints` (producing `wall_network`) was required to infer room boundaries via `trace_rooms`.  
- `trace_rooms` output `room_boundaries`, which directly enabled `build_floor_slabs` to generate `floor_slabs`.  
- Submission via `publish` succeeded only after `floor_slabs` was confirmed in inventory.  

**Untested Possibilities**:  
- Whether `extrude_walls` or `build_wall_footprints` could substitute for `weld_endpoints`/`trace_rooms` (evidence does not rule this out).  
- Alternative calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) may be redundant here but are not proven unnecessary.  

**Limitations**:  
- This sequence is validated for this instance but may not generalize to cases requiring wall solids or door positioning (e.g., `resolve_door_positions`/`cut_openings` are untested here).  
- Starting_stock assumptions (e.g., pre-existing `assembled_plan`) may not hold in other scenarios.  

**Applicability**:  
- Use this rule when the target is `floor_slabs` and starting_stock includes plan geometry (`assembled_plan`, `split_axes`).  
- Reorder steps only if dependencies (e.g., `wall_network` → `room_boundaries`) are preserved.

## Workflow
1. [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings]
2. Execute `weld_endpoints` to generate `wall_network` from input geometry.
3. Use `trace_rooms` to derive `room_boundaries` from `wall_network`.
4. Apply `build_floor_slabs` to produce `floor_slabs` based on `room_boundaries`.

## Verification
Confirm `floor_slabs` is in inventory after executing the sequence. If walls_with_openings are required, verify they are also available via the reuse reference.

## Constraints / Guardrails
- The `extrude-walls-cut-openings-sequence` must be executed before `trace_rooms` if walls_with_openings are needed.
- Cannot reuse wall_solids from prior processing (single-use constraint).
- Requires sufficient work units to complete all operations.
- Cannot be applied if wall_network or door_positions are missing.
