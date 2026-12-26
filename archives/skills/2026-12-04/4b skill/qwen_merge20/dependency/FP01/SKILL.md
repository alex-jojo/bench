

```markdown
# Skill: Complete Floor-Plan Model Work Order

## Application Procedure
1. **Inspect Inventory**: Begin by calling `inspect` to confirm available outputs and remaining work units.
2. **Determine Deliverable**: Identify the target deliverable (e.g., "Deliver the walls with all scheduled openings cut" or "Deliver the floor slab for every enclosed room").
3. **Execute Required Tools**: Follow the validated sequence of tools to generate all required outputs in the inventory.
4. **Submit**: Call `publish` only when all artifacts in the required output list are confirmed in the inventory.

---

## Conditional Rules

### 1. **Deliverable: "Deliver the walls with all scheduled openings cut"**
- **Required Output**: `walls_with_openings`
- **Sequence**:
  1. **`extrude_walls`** (produces `wall_solids`) → prerequisite for `cut_openings`.
  2. **`resolve_door_positions`** (produces `door_positions`) → prerequisite for `cut_openings`.
  3. **`cut_openings`** (produces `walls_with_openings`) → final step.  
- **Prerequisites**: `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`) must be in the inventory before `cut_openings`.

### 2. **Deliverable: "Deliver the floor slab for every enclosed room"**
- **Required Output**: `floor_slabs`
- **Sequence**:
  1. **`trace_rooms`** (produces `room_boundaries`) → prerequisite for `build_floor_slabs`.
  2. **`weld_endpoints`** (produces `wall_network`) → prerequisite for `trace_rooms`.
  3. **`build_floor_slabs`** (produces `floor_slabs`) → final step.  
- **Prerequisites**: `room_boundaries` (from `trace_rooms`) and `wall_network` (from `weld_endpoints`) must be in the inventory before `build_floor_slabs`.

### 3. **Deliverable: "Deliver the complete model" (includes floor_slabs, walls_with_openings, room_boundaries)**
- **Required Outputs**: `floor_slabs`, `walls_with_openings`, `room_boundaries`
- **Sequence**:
  1. **`stitch_sheets`** (produces `assembled_plan`) → prerequisite for `trace_rooms`.
  2. **`extract_wall_axes`** (produces `wall_axes`) → prerequisite for `split_intersections`.
  3. **`split_intersections`** (produces `split_axes`) → prerequisite for `weld_endpoints`.
  4. **`weld_endpoints`** (produces `wall_network`) → prerequisite for `trace_rooms`.
  5. **`trace_rooms`** (produces `room_boundaries`) → prerequisite for `build_floor_slabs`.
  6. **`extrude_walls`** (produces `wall_solids`) → prerequisite for `cut_openings`.
  7. **`resolve_door_positions`** (produces `door_positions`) → prerequisite for `cut_openings`.
  8. **`cut_openings`** (produces `walls_with_openings`) → final step.
  9. **`build_floor_slabs`** (produces `floor_slabs`) → final step.

---

## Unresolved Cases
1. **Alternative Pathways for `resolve_door_positions`**:
   - The trajectory does not test whether `resolve_door_positions` could bypass `wall_network` (e.g., using `wall_axes` or `split_axes` directly). 
   - The validated sequence uses `weld_endpoints` to generate `wall_network`, which is explicitly required by the trajectory.

2. **Resource Allocation**:
   - The work order has 12 work units, but the validated trajectory uses 6 (steps 6–9). Unresolved whether alternative resource allocations (e.g., skipping `build_floor_slabs` for `floor_slabs`) are possible without violating the task’s requirements.

3. **Role of `split_axes`**:
   - The starting stock includes `split_axes`, but its role in the validated sequence is unexplored. It may not be critical for the deliverable, as the trajectory confirms `walls_with_openings` and `floor_slabs` via the documented steps.

4. **Mosaic Calibration**:
   - The starting stock includes `east_metric` and `west_metric`, but `calibrate_mosaic` (produces `metric_mosaic`) is not used in the validated sequence. Its necessity for the final model is ambiguous.

---

## Notes
- **Single-Use Processing**: Repeating completed tools (e.g., `extrude_walls` after `wall_solids` is already present) voids the candidate. The validated sequence avoids this.
- **Publication Rules**: `publish` is only valid when all required outputs are in the confirmed inventory. Missing artifacts (e.g., `floor_slabs`, `walls_with_openings`) void the candidate.
- **Tool Specificity**: 
  - `build_floor_slabs` is the only tool producing `floor_slabs`.
  - `cut_openings` is the only tool producing `walls_with_openings`.
  - `resolve_door_positions` is the only tool producing `door_positions`.

```