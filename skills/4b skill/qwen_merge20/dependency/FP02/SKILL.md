

```markdown
# FP02 Work Order Skill

## Application Procedure
1. **Initialize Inventory**: Confirm available outputs from `starting_stock` (e.g., `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`).

2. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes` for structural alignment.

3. **Split Intersections**: Apply `split_intersections` to produce `split_axes` for axis refinement.

4. **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network` for wall connectivity.

5. **Resolve Door Positions**: Use `resolve_door_positions` to generate `door_positions` (requires `wall_axes` and `split_axes`).

6. **Extrude Walls**: Run `extrude_walls` to create `wall_solids` (requires `wall_network`).

7. **Cut Openings**: Apply `cut_openings` to generate `walls_with_openings` (requires `wall_solids` and `door_positions`).

8. **Trace Rooms**: Use `trace_rooms` to produce `room_boundaries` (requires `wall_network`).

9. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` (requires `room_boundaries` and `wall_network`).

10. **Publish**: Only call `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`, `door_positions`) are confirmed in the inventory.

---

## Conditional Rules
- **Single-Use Processing**: Repeating completed tools (e.g., `split_intersections`) voids the candidate. Only execute tools once.
- **Dependency Chain**: 
  - `resolve_door_positions` requires `wall_axes` and `split_axes` (from steps 2-3).
  - `cut_openings` requires `wall_solids` (from step 6) and `door_positions` (from step 5).
  - `build_floor_slabs` requires `room_boundaries` (from step 8) and `wall_network` (from step 4).
- **Inventory Reuse**: Reuse `assembled_plan` and `metric_mosaic` from starting stock unless explicitly overridden.
- **Publication Requirements**: 
  - `complete_model` requires both `floor_slabs` and `walls_with_openings`.
  - Missing any required output (e.g., `floor_slabs`) results in `publish` rejection.

---

## Resolved Cases
- **`door_positions`**: Must be generated via `resolve_door_positions` (no alternative tools produce it).
- **`walls_with_openings`**: Must be generated via `cut_openings` (no alternative paths validated).
- **`floor_slabs`**: Must be generated via `build_floor_slabs` (no alternative methods confirmed).

---

## Unresolved Cases
- **Alternative Path for `door_positions`**: Could `door_positions` be derived from `wall_solids` or `wall_network` without `resolve_door_positions`? No evidence confirms this.
- **Alternative Path for `floor_slabs`**: Could `floor_slabs` be inferred from `room_boundaries` or `wall_solids` without `build_floor_slabs`? No evidence confirms this.
- **Role of `metric_mosaic`**: Its impact on `walls_with_openings` or `complete_model` is unexplored in this instance.

---

## Exceptions
- **Missing `build_floor_slabs`**: If omitted, `publish` fails due to missing `floor_slabs` (required for `complete_model`).
- **Missing `cut_openings`**: If omitted, `publish` fails due to missing `walls_with_openings` (required for `complete_model`).
- **Reusing Completed Tools**: Repeating `split_intersections` or `weld_endpoints` voids the candidate (per rules).

---

## Notes
- **Order Sensitivity**: Steps must follow the dependency chain (e.g., `split_intersections` before `weld_endpoints`).
- **Starting Stock**: `assembled_plan` and `metric_mosaic` are reusable but not replaceable for `complete_model` validation.
- **Publication Logic**: `publish` is only valid when all artifacts explicitly named in the target (`complete_model`) are confirmed in the inventory.
```