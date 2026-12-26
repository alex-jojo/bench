

```markdown
# FP09 Work Order Execution Skill: Structural Model Assembly with Door Openings

## Application Procedure

1. **Inventory Check**  
   Use `inspect` to confirm starting_stock contents. If `assembled_plan` is present, skip calibration/stitching steps (R02, R12, R18). If `east_metric` and `west_metric` are missing, execute `calibrate_west_sheet` and `calibrate_east_sheet` before `stitch_sheets`.

2. **Assemble Plan**  
   - If `assembled_plan` is not in inventory:  
     1. `calibrate_west_sheet` → `calibrate_east_sheet` → `stitch_sheets` (R01, R11).  
   - If `assembled_plan` is available, proceed to wall-axis processing.

3. **Wall Geometry Processing**  
   - `extract_wall_axes` → `split_intersections` → `weld_endpoints` to produce `wall_network` (R01, R14, R16).  
   - If `wall_network` is already in inventory, skip prior steps (R18).

4. **Door Positioning**  
   - If `door_positions` is not in inventory:  
     1. `resolve_door_positions` (R01, R07, R15).  
   - If `door_positions` is preloaded in starting_stock, skip this step (R04).

5. **Room Boundaries & Floor Slabs**  
   - If `room_boundaries` is not in inventory:  
     1. `trace_rooms` → `build_floor_slabs` (R03, R06, R13).  
   - If `room_boundaries` is available in starting_stock, skip `trace_rooms` (R18).

6. **Wall Construction with Openings**  
   - If `walls_with_openings` is not in inventory:  
     1. `build_wall_footprints` → `extrude_walls` → `cut_openings` (R04, R14, R17).  
   - If `wall_solids` is preloaded, skip `extrude_walls` (R17).

7. **Final Publication**  
   - Confirm inventory contains:  
     - `floor_slabs` (from R03, R06, R13)  
     - `walls_with_openings` (from R04, R14, R17)  
     - `door_positions` (from R01, R07, R15)  
   - Execute `publish` only when all required artifacts are confirmed (R01, R14).

---

## Conditional Rules

| Condition | Required Action | Exception/Alternative |
|---------|------------------|------------------------|
| `assembled_plan` in starting_stock | Skip calibration/stitching | None |
| `door_positions` in starting_stock | Skip `resolve_door_positions` | None |
| `wall_network` in inventory | Skip `split_intersections`/`weld_endpoints` | Only if `wall_network` is valid (R18) |
| `room_boundaries` in starting_stock | Skip `trace_rooms` | May require `build_floor_slabs` (R18) |
| `wall_solids` in starting_stock | Skip `extrude_walls` | Only if `wall_solids` are valid (R17) |

---

## Unresolved Cases

1. **Room Boundaries Dependency**  
   - Is `trace_rooms` strictly required for `build_floor_slabs`, or can `room_boundaries` be inferred from `wall_network` (R18)?  
   - Evidence from R03 and R06 suggests `trace_rooms` is mandatory, but R18 implies preloaded `room_boundaries` may bypass it.

2. **Calibration Redundancy**  
   - If `east_metric` and `west_metric` are already in starting_stock, can `stitch_sheets` be skipped? (R02, R12)  
   - Trajectory R12 confirms this is valid, but R01 shows a full calibration workflow.

3. **Door Positioning Order**  
   - Can `resolve_door_positions` be executed before `weld_endpoints` (i.e., before wall network is complete)? (R07)  
   - Trajectory R07 failed without this step, but R15 confirms it must follow `wall_network`.

4. **Publication Requirements**  
   - Does `complete_model` require both `floor_slabs` and `walls_with_openings`, or is one sufficient? (R08, R19)  
   - R08 shows `walls_with_openings` was missing at publication, but R14 confirms both are required.

5. **Redundant Processing**  
   - If `split_axes` is already in inventory, can `split_intersections` be skipped? (R02, R19)  
   - Trajectory R19 failed without `weld_endpoints`, but R18 bypassed it with preloaded `wall_network`.

---

## Notes

- **Inventory Conflicts**: Repeating a completed operation (e.g., re-running `build_floor_slabs`) voids the candidate (R03, R13). Always verify inventory before executing steps.  
- **Work Unit Constraints**: If work_units are zero, `extrude_walls` and `cut_openings` will fail (R14). Prioritize steps that consume fewer resources.  
- **Publication Validity**: `publish` must be called only when all deliverables (`floor_slabs`, `walls_with_openings`, `door_positions`) are confirmed (R01, R14).
```