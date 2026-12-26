

```markdown
# FP08: Floor-Plan Model Completion Skill

## Application Procedure

1. **Generate Wall Network**  
   - Execute `split_intersections` (on `wall_axes`) → produces `split_axes`  
   - Execute `weld_endpoints` (on `split_axes`) → produces `wall_network`  

2. **Prepare Wall Footprints**  
   - Execute `build_wall_footprints` (using `wall_network`) → produces `wall_footprints`  

3. **Generate Wall Solids**  
   - Execute `extrude_walls` (on `wall_footprints`) → produces `wall_solids`  

4. **Define Room Boundaries**  
   - Execute `trace_rooms` (using `wall_footprints`) → produces `room_boundaries`  

5. **Generate Floor Slabs**  
   - Execute `build_floor_slabs` (using `room_boundaries`) → produces `floor_slabs`  

6. **Resolve Door Positions**  
   - Execute `resolve_door_positions` (using `wall_solids`) → produces `door_positions`  

7. **Cut Wall Openings**  
   - Execute `cut_openings` (using `wall_solids` and `door_positions`) → produces `walls_with_openings`  

8. **Submit Deliverable**  
   - Confirm `floor_slabs` and `walls_with_openings` are in inventory.  
   - Execute `publish` to finalize the `complete_model`.

---

## Conditional Rules

### Required Dependencies
- `extrude_walls` must precede `resolve_door_positions` and `cut_openings` (tool definitions require `wall_solids` for these steps).
- `resolve_door_positions` must be executed before `cut_openings` (observed in R04, R11, R17).
- `build_floor_slabs` requires `room_boundaries` from `trace_rooms` (R08, R15).
- `publish` is valid **only** when both `floor_slabs` and `walls_with_openings` are confirmed in inventory (R03, R13, R18).

### Optional/Contextual Tools
- `split_intersections` and `weld_endpoints` are required for `wall_network` (R05, R12), but untested if `wall_network` can be derived from `wall_axes` directly.
- `trace_rooms` is required for `floor_slabs` (R08, R15), but untested if `room_boundaries` can be bypassed (e.g., if already in `starting_stock`).
- `calibrate_mosaic`, `calibrate_east_sheet`, or `calibrate_west_sheet` are **not required** if `metric_mosaic` and `assembled_plan` are already in `starting_stock` (R02, R10, R16).

### Reordering Risks
- Repeating `extrude_walls` or `resolve_door_positions` **voids the candidate** (R04, R17).
- Skipping `weld_endpoints` or `split_intersections` **fails** to generate `wall_network` (R05, R12).
- `trace_rooms` must be completed **before** `build_floor_slabs` (R12, R15).

---

## Unresolved Cases

1. **Room Boundaries Dependency**  
   - Is `trace_rooms` strictly required for `build_floor_slabs`, or can `room_boundaries` be derived from `assembled_plan` or `wall_network`? (Untested in R12, R15)

2. **Door Positioning Alternatives**  
   - Can `resolve_door_positions` be skipped if `door_positions` are implicitly embedded in `assembled_plan` or `metric_mosaic`? (Unconfirmed in R17, R19)

3. **Wall Network Alternatives**  
   - Could `wall_network` be generated without `split_intersections` and `weld_endpoints` (e.g., from `wall_axes` directly)? (Untested in R05, R12)

4. **Calibration Redundancy**  
   - Is `calibrate_mosaic` redundant if `metric_mosaic` is already in `starting_stock`? (R02, R10 suggest it is, but untested in other contexts)

5. **Order Flexibility**  
   - Can `cut_openings` be executed before `build_floor_slabs` (i.e., reorder steps 5 and 7)? (Unconfirmed in R16, R20)

---

## Key Constraints

- **Inventory Validation**: Always use `inspect` to confirm available outputs before proceeding (R01, R06).
- **Single-Use Processing**: Repeating any tool (e.g., `extrude_walls`, `cut_openings`) voids the candidate (R04, R17).
- **Starting Stock**: Assume `assembled_plan`, `metric_mosaic`, and `wall_axes` are preloaded unless stated otherwise (R02, R10, R16).

---

## Example Trajectory (R13)
1. `split_intersections` → `split_axes`  
2. `weld_endpoints` → `wall_network`  
3. `build_wall_footprints` → `wall_footprints`  
4. `extrude_walls` → `wall_solids`  
5. `trace_rooms` → `room_boundaries`  
6. `build_floor_slabs` → `floor_slabs`  
7. `resolve_door_positions` → `door_positions`  
8. `cut_openings` → `walls_with_openings`  
9. `publish` (confirmed deliverable: `complete_model`)
```