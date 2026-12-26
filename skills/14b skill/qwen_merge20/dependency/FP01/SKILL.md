

# Skill: Construct and Submit Architectural Models

## Application Procedure

1. **Inspect Inventory**: Use `inspect` to determine available_outputs and episode_completed_operations. Identify missing prerequisites for the target deliverable.
2. **Calibrate Fragments**: If `assembled_plan` is missing, calibrate all uncalibrated fragments (e.g., `calibrate_west_sheet`, `calibrate_east_sheet`) and use `stitch_sheets` to produce it.
3. **Process Wall Geometry**:
   - **Extract and Split Axes**: Run `extract_wall_axes` → `split_intersections` to generate `split_axes`.
   - **Form Wall Network**: Use `weld_endpoints` to create `wall_network`.
4. **Deliverable-Specific Steps**:
   - **For `door_positions`**:
     - Ensure `wall_network` is complete.
     - Run `resolve_door_positions` to produce `door_positions`.
   - **For `walls_with_openings`**:
     - Build wall footprints: `build_wall_footprints` → `extrude_walls` to create `wall_solids`.
     - Resolve door positions: `resolve_door_positions` (requires `wall_solids`).
     - Cut openings: `cut_openings` to produce `walls_with_openings`.
   - **For `floor_slabs`**:
     - Trace rooms: `trace_rooms` to produce `room_boundaries`.
     - Build slabs: `build_floor_slabs` using `room_boundaries`.
5. **Submit**: Use `publish` only when all required outputs for the deliverable are confirmed in inventory.

---

## Conditional Rules

### Required Sequences
- **`door_positions`** → `wall_network` (via `weld_endpoints`) → `split_axes` (via `split_intersections`) → `wall_axes` (via `extract_wall_axes`) → `assembled_plan` (via `stitch_sheets`) → `west_metric`/`east_metric` (via calibration).
- **`walls_with_openings`** → `wall_solids` (via `extrude_walls`) → `door_positions` (via `resolve_door_positions`) → `cut_openings`.
- **`floor_slabs`** → `room_boundaries` (via `trace_rooms`) → `wall_network` (via `weld_endpoints`).

### Inventory Constraints
- Reuse existing outputs (e.g., `assembled_plan`, `wall_axes`) to avoid redundant processing.
- **Failed submissions** confirm missing outputs (e.g., `floor_slabs` or `walls_with_openings`).

### Precedence
- **`split_intersections`** must precede **`weld_endpoints`** to form a coherent wall network.
- **`resolve_door_positions`** requires **`wall_solids`** (from `extrude_walls`) for accurate positioning.

---

## Unresolved Cases

- **Reordering**: Could `split_intersections` and `weld_endpoints` be reversed if `wall_network` is precomputed? (Unconfirmed.)
- **Alternative Paths**: Could `trace_rooms` be bypassed if `room_boundaries` are pre-supplied? (Untested.)
- **Tool Substitution**: Is `calibrate_mosaic` (producing `metric_mosaic`) ever required for `floor_slabs` or `walls_with_openings`? (No evidence in this instance.)

---

## Output Requirements

- **Submission** (`publish`) is valid only when:
  - `door_positions` is confirmed for `door_position` deliverables.
  - `walls_with_openings` is confirmed for wall deliverables.
  - `floor_slabs` is confirmed for floor deliverables.
  - All intermediate dependencies (e.g., `room_boundaries`, `wall_network`) are in inventory.

- **Failed submissions** must be retried after addressing missing outputs (e.g., `floor_slabs` in R03, `walls_with_openings` in R08).

---

## Notes

- **Work Units**: Avoid repeating completed operations (e.g., `extrude_walls`) to prevent voiding the candidate.
- **Starting Stock**: If `east_metric` or `west_metric` are missing, calibrate the respective fragment before proceeding.
- **Completeness**: Ensure all deliverable-specific outputs are explicitly generated (e.g., `floor_slabs` cannot be inferred from `assembled_plan` alone).