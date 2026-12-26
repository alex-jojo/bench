

```markdown
# Skill: Complete Model Construction

## Application Procedure
To generate the `complete_model` deliverable, follow this sequence of processing steps:

1. **Calibrate Fragments**  
   - Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Use `stitch_sheets` to generate `assembled_plan` (from starting stock).

2. **Extract and Split Axes**  
   - Run `extract_wall_axes` to produce `wall_axes`.  
   - Execute `split_intersections` to generate `split_axes`.

3. **Weld Endpoints**  
   - Use `weld_endpoints` to create `wall_network`.

4. **Resolve Door Positions**  
   - Run `resolve_door_positions` to generate `door_positions`.  
   - This step is **required** and **cannot be skipped** (as confirmed by R07 and R15).

5. **Trace Rooms**  
   - Execute `trace_rooms` to produce `room_boundaries`.

6. **Build Floor Slabs**  
   - Run `build_floor_slabs` to generate `floor_slabs`.  
   - This step is **required** and **cannot be skipped** (as confirmed by R03 and R13).

7. **Extrude Walls**  
   - Execute `extrude_walls` to produce `wall_solids`.  
   - This step is **required** and **cannot be skipped** (as confirmed by R05 and R10).

8. **Cut Openings**  
   - Run `cut_openings` to generate `walls_with_openings`.  
   - This step is **required** and **cannot be skipped** (as confirmed by R04 and R08).

9. **Publish**  
   - Use `publish` only when all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `room_boundaries`, `assembled_plan`, and `wall_network`) are confirmed in `available_outputs`.

---

## Conditional Rules

- **`resolve_door_positions`**:  
  - **Required**: Must be executed after `weld_endpoints` and `split_intersections` (R01, R12).  
  - **Output**: `door_positions` is **not automatically generated** by prior steps (R07).  

- **`build_floor_slabs`**:  
  - **Required**: Must be executed after `trace_rooms` and `weld_endpoints` (R09, R11).  
  - **Output**: `floor_slabs` is **not automatically generated** by prior steps (R03, R13).  

- **`extrude_walls`**:  
  - **Required**: Must be executed before `cut_openings` (R08, R10).  
  - **Output**: `wall_solids` is **not automatically generated** by prior steps (R05, R10).  

- **`cut_openings`**:  
  - **Required**: Must be executed after `extrude_walls` and `resolve_door_positions` (R05, R14).  
  - **Output**: `walls_with_openings` is **not automatically generated** by prior steps (R04, R08).  

- **`stitch_sheets`**:  
  - **Optional**: If `assembled_plan` is not in starting stock, must be executed to generate it (R01, R18).  

- **`trace_rooms`**:  
  - **Optional**: If `room_boundaries` are not required, can be skipped (R09, R11).  

---

## Unresolved Cases

1. **`door_positions` without `wall_network`**:  
   - The trajectory assumes `wall_network` is required for accurate door positioning (R01, R12). However, it is **uncertain** whether `door_positions` could be generated without it (R01).

2. **`floor_slabs` without `room_boundaries`**:  
   - The trajectory assumes `room_boundaries` are required for floor slab generation (R09, R11). However, it is **uncertain** whether `floor_slabs` could be generated without them (R09).

3. **`walls_with_openings` without `wall_solids`**:  
   - The trajectory assumes `wall_solids` are required for opening cutting (R05, R10). However, it is **uncertain** whether `walls_with_openings` could be generated without them (R04, R08).

4. **`resolve_door_positions` without `split_intersections`**:  
   - The trajectory assumes `split_intersections` is required for door positioning (R01, R12). However, it is **uncertain** whether `resolve_door_positions` could be executed without it (R01).

5. **`build_floor_slabs` without `wall_network`**:  
   - The trajectory assumes `wall_network` is required for floor slab generation (R09, R11). However, it is **uncertain** whether `build_floor_slabs` could be executed without it (R09).

---

## Evidence-Ruled-Out Cases

- **Missing `floor_slabs`**:  
  - The `publish` action fails if `floor_slabs` is not generated (R03, R13). `build_floor_slabs` must be executed to produce it.

- **Missing `walls_with_openings`**:  
  - The `publish` action fails if `walls_with_openings` is not generated (R04, R08). `cut_openings` must be executed to produce it.

- **Missing `door_positions`**:  
  - The `publish` action fails if `door_positions` is not generated (R07, R15). `resolve_door_positions` must be executed to produce it.

---

## Notes

- **Single-Use Processing**: All tools are single-use and irreversible once executed (R01, R03). Repeating or skipping steps voids the candidate.
- **Work Units**: Ensure sufficient work units are available for each step (R03, R13).
- **Starting Stock**: Use `assembled_plan` (from starting stock) if available (R01, R18).
```