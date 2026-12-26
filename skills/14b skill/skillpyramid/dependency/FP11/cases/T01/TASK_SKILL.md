# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model (`complete_model`) containing room floor slabs (`floor_slabs`) and walls with scheduled openings (`walls_with_openings`) from source sheets.

## Possible Strategies
1. Calibrate and stitch drawing fragments into a unified plan
2. Process wall axes and construct wall network
3. Build room boundaries and floor slabs
4. Construct walls, resolve door positions, and cut openings
5. Verify all required outputs before publication

## Retrieved Lessons
- **floor-plan-model-assembly-workflow** establishes the core sequence: calibrate fragments → stitch → extract axes → process walls → resolve doors → publish
- **dependency-fp11-r09** confirms that `extrude_walls` → `cut_openings` is mandatory for `walls_with_openings`
- **dependency-fp11-r17** emphasizes that `resolve_door_positions` must precede `cut_openings` and that redundant steps like `build_floor_slabs` should be avoided unless required
- **dependency-fp11-r14** validates that `trace_rooms` must precede `build_floor_slabs` to define room boundaries

## Execution Checklist
1. **Verify Starting Stock**  
   Confirm `source_sheets` is available. If fragments need calibration, execute `calibrate_east_sheet` and `calibrate_west_sheet` first.

2. **Stitch Drawing Fragments**  
   Use `stitch_sheets` to produce `assembled_plan` (required for downstream operations).

3. **Extract and Process Wall Axes**  
   - Run `extract_wall_axes`  
   - Split intersections with `split_intersections`  
   - Weld endpoints using `weld_endpoints` to form `wall_network`

4. **Identify Room Boundaries**  
   Execute `trace_rooms` to generate `room_boundaries` (required input for `build_floor_slabs`).

5. **Construct Floor Slabs**  
   Use `build_floor_slabs` (requires `room_boundaries` from step 4).

6. **Build Wall Structures with Openings**  
   - Run `build_wall_footprints`  
   - Extrude to full height with `extrude_walls` (produces `wall_solids`)  
   - Resolve door positions using `resolve_door_positions` (requires `wall_solids`)  
   - Cut openings with `cut_openings` (requires both `wall_solids` and `door_positions`)

7. **Final Verification**  
   Use `inspect` to confirm presence of:  
   - `floor_slabs` (from step 5)  
   - `walls_with_openings` (from step 6)  

8. **Publish Complete Model**  
   Execute `publish` only when all required outputs are confirmed in inventory.

## Cautions
- **Strict Ordering Required**: Repeating operations or skipping steps (e.g., omitting `split_intersections` or `trace_rooms`) voids the candidate.
- **Resource Constraints**: With only 12 work units and 14 calls available, avoid redundant steps like unnecessary inspections or recalibrations.
- **Publication Dependency**: `publish` fails if `walls_with_openings` is missing (common failure in R09/R17 trajectories).
- **Input Validation**: Ensure `wall_solids` is available before `resolve_door_positions` and `cut_openings`.

Current observations and environment feedback always override this skill.