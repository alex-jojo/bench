

```markdown
# Floor-Plan Model Completion Skill (FP08)

## Application Procedure
1. **Initialize Inventory**: Confirm starting_stock includes `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes`, and `wall_network`.
2. **Extract Wall Axes**: Use `extract_wall_axes` to define structural boundaries.
3. **Split Intersections**: Apply `split_intersections` to resolve axis crossings.
4. **Weld Endpoints**: Execute `weld_endpoints` to form a coherent wall network.
5. **Build Wall Footprints**: Use `build_wall_footprints` from the wall network.
6. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries`.
7. **Extrude Walls**: Generate `wall_solids` via `extrude_walls`.
8. **Resolve Door Positions**: Use `resolve_door_positions` with `room_boundaries` and `wall_network` to produce `door_positions`.
9. **Cut Openings**: Apply `cut_openings` using `wall_solids` and `door_positions` to create `walls_with_openings`.
10. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries`.
11. **Publish**: Submit via `publish` only if all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `assembled_plan`, `metric_mosaic`) are confirmed in inventory.

## Conditional Rules
- **Dependency Chain**: 
  - `build_wall_footprints` requires `split_axes` (from `split_intersections`) and `wall_network` (from `weld_endpoints`).
  - `trace_rooms` must precede `build_floor_slabs` to generate `room_boundaries`.
  - `resolve_door_positions` depends on `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`).
  - `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).
  - `build_floor_slabs` is mandatory for `publish` to satisfy "complete_model" deliverables.

- **Order Constraints**:
  - `extrude_walls` must precede `cut_openings` (R04, R09, R14).
  - `resolve_door_positions` must occur before `cut_openings` (R14, R18).
  - `trace_rooms` must precede `build_floor_slabs` (R02, R12).

- **Inventory Validation**:
  - `publish` is only valid if `floor_slabs`, `walls_with_openings`, and `room_boundaries` are confirmed.
  - Missing any of these artifacts (e.g., `floor_slabs`) results in publication rejection (R03, R15).

## Resolved Cases
- **Mandatory Steps**:
  - `split_intersections` → `weld_endpoints` → `build_wall_footprints` (R02, R12).
  - `trace_rooms` → `build_floor_slabs` (R02, R12).
  - `extrude_walls` → `cut_openings` (R04, R09, R14).
  - `resolve_door_positions` → `cut_openings` (R14, R18).

- **Excluded Alternatives**:
  - `trace_rooms` is not a prerequisite for `walls_with_openings` (R06).
  - `build_floor_slabs` cannot be skipped if "complete_model" is required (R03).
  - `cut_openings` cannot proceed without `wall_solids` or `door_positions` (R04, R11).

## Unresolved Cases
- **Alternative Sequences**:
  - Could `split_intersections` or `weld_endpoints` be omitted if `wall_network` is derived differently? (R02, R12).
  - Could `build_floor_slabs` be skipped if room boundaries are inferred from `wall_network`? (R02).
  - Could `resolve_door_positions` be executed before `trace_rooms`? (R01).

- **Tool Redundancy**:
  - Is `split_intersections` necessary if `wall_network` is already complete? (R02).
  - Could `cut_openings` be applied to `wall_footprints` instead of `wall_solids`? (R04).

## Exceptions and Precedence
- **Starting Stock**: 
  - `assembled_plan` and `metric_mosaic` are pre-aligned, eliminating need for `calibrate_*` tools (R10).
  - `wall_network` and `wall_footprints` are pre-processed, bypassing `extract_wall_axes` (R02).
- **Failure Scenarios**:
  - Omitting `build_floor_slabs` voids publication (R03).
  - Missing `wall_solids` or `door_positions` prevents `cut_openings` (R04, R11).

## Citation
This skill synthesizes dependencies from trajectories R01–R20, prioritizing validated sequences (e.g., R02, R14, R19) while noting unresolved ambiguities. Steps are ordered to ensure all prerequisites are met before critical actions like `publish`.
```