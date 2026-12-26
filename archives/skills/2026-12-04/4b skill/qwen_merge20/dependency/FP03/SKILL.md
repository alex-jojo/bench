

```markdown
# Skill: Floor Plan Construction for Complete Model

## Application Procedure
1. **Check Starting Stock**: Begin with available outputs from `starting_stock`. If missing, perform necessary steps.
2. **Calibrate Sheets**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric` (prerequisites for wall axis extraction).
3. **Stitch Fragments**: Use `stitch_sheets` to generate `assembled_plan` (required for wall axis extraction).
4. **Extract Wall Axes**: Apply `extract_wall_axes` to produce `wall_axes`.
5. **Split Intersections**: Use `split_intersections` to generate `split_axes`.
6. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`.
7. **Trace Rooms**: Run `trace_rooms` to create `room_boundaries`.
8. **Build Floor Slabs**: Use `build_floor_slabs` to generate `floor_slabs` (required for `complete_model`).
9. **Resolve Door Positions**: Apply `resolve_door_positions` to produce `door_positions`.
10. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` (required for `cut_openings`).
11. **Cut Openings**: Execute `cut_openings` to produce `walls_with_openings`.
12. **Publish**: Submit using `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`) are confirmed in the inventory.

---

## Conditional Rules

### Required for `complete_model`:
- **`build_floor_slabs`** must be executed (required for `floor_slabs`).
- **`resolve_door_positions`** and **`cut_openings`** are mandatory to generate `door_positions` and `walls_with_openings`.
- **`extrude_walls`** must precede `cut_openings` to produce `wall_solids`.

### Prerequisites:
- **`calibrate_east_sheet`** and **`calibrate_west_sheet`** are required if `east_metric` and `west_metric` are not in `starting_stock`.
- **`stitch_sheets`** is mandatory if `assembled_plan` is not in `starting_stock`.
- **`extract_wall_axes`** is required if `wall_axes` are not in `starting_stock`.

### Exclusions:
- **`calibrate_mosaic`** cannot replace `stitch_sheets` (untested, but `stitch_sheets` is explicitly required for `assembled_plan`).
- **`wall_solids`** must be generated via `extrude_walls` (not derivable from `wall_network` or `assembled_plan`).

---

## Unresolved Cases

1. **Alternative to `stitch_sheets`**: Could `calibrate_mosaic` replace `stitch_sheets` for assembling fragments? Unverified; `stitch_sheets` is explicitly required for `assembled_plan`.
2. **Deriving `walls_with_openings`**: Can `walls_with_openings` be generated without `cut_openings` (e.g., via `wall_solids` or `wall_network`)? No—`cut_openings` is the only tool that produces this output.
3. **Door Positions Without `resolve_door_positions`**: Could `door_positions` be inferred from `wall_axes` or `wall_network`? No—`resolve_door_positions` is the sole tool to generate this output.
4. **`build_floor_slabs` Dependency**: Can `floor_slabs` be derived from `room_boundaries` or `assembled_plan`? No—`build_floor_slabs` is the only tool that produces `floor_slabs`.

---

## Key Constraints
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls` after `wall_solids` is in inventory) voids the candidate.
- **Publication Trigger**: `publish` is valid only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`) are in the confirmed inventory.
- **Failure Conditions**: Missing `build_floor_slabs`, `cut_openings`, or `resolve_door_positions` leads to `candidate_void` and rejected `publish`.

---

## Notes
- **Order of Operations**: `calibrate_east_sheet`/`calibrate_west_sheet` → `stitch_sheets` → `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `resolve_door_positions` → `extrude_walls` → `cut_openings`.
- **Starting Stock**: If `assembled_plan`, `wall_network`, or `room_boundaries` are in `starting_stock`, skip redundant steps (e.g., `calibrate_east_sheet` if `east_metric` is already present).
- **Work Units**: Use only necessary steps to minimize work units; avoid irreversible processing unless required.
```