# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated floors, walls, and door openings from source sheets, ensuring all required outputs are available before final submission.

## Possible Strategies
1. Calibrate source sheets (east/west fragments) for metric alignment
2. Construct wall footprints and extrude to full-height solids
3. Cut scheduled openings in wall solids using resolved door positions
4. Assemble plan fragments into a unified metric mosaic
5. Verify all components are in inventory before final submission

## Retrieved Lessons
- **Calibration First**: East and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`) as shown in dependency-fp09-r18.
- **Wall Construction Sequence**: Floor slabs (`build_floor_slabs`) must precede wall extrusion (`extrude_walls`) per dependency-fp09-r18. Door positions (`resolve_door_positions`) are mandatory for openings (`cut_openings`) as per dependency-fp09-r15.
- **Assembled Plan Dependency**: The `assembled_plan` from `stitch_sheets` is required for final calibration (`calibrate_mosaic`) and publication.

## Execution Checklist
1. **Calibrate Fragments**  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare metric-aligned fragments  
   - Verify `east_metric` and `west_metric` are in inventory  

2. **Stitch Fragments**  
   - Execute `stitch_sheets` to create `assembled_plan`  
   - Confirm `assembled_plan` appears in available_outputs  

3. **Build Floor Slabs**  
   - Run `build_floor_slabs` to generate `floor_slabs`  
   - Check inventory includes `floor_slabs`  

4. **Extrude Walls**  
   - Use `extrude_walls` to create `wall_solids`  
   - Ensure `wall_solids` is available  

5. **Resolve Door Positions**  
   - Execute `resolve_door_positions` to produce `door_positions`  
   - Verify `door_positions` is in inventory  

6. **Cut Openings**  
   - Run `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`  
   - Confirm `walls_with_openings` appears  

7. **Final Calibration**  
   - Use `calibrate_mosaic` on `assembled_plan` for metric consistency  
   - Ensure all components (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present  

8. **Submit Model**  
   - Execute `publish` only when all required outputs are confirmed in inventory  

## Cautions
- **No Repeats**: Tools like `build_floor_slabs` and `extrude_walls` are single-use; repeating them voids the candidate  
- **Order Matters**: Wall solids must exist before `cut_openings`; door positions are mandatory for openings  
- **Complete Inventory**: `publish` requires `floor_slabs`, `walls_with_openings`, and `assembled_plan` to be present  
- **Calibration Dependency**: `calibrate_mosaic` requires the `assembled_plan` from `stitch_sheets`  

Current observations and environment feedback always override this skill.