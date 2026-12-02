# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with calibrated drawings, extruded walls, and scheduled door openings.

## Possible Strategies
1. **Fragment Assembly**: Stitch east and west fragments into a unified plan.
2. **Calibration**: Align fragments into a metric mosaic for accurate measurements.
3. **Structural Extraction**: Derive wall axes and network from the plan.
4. **Wall Construction**: Build footprints and extrude them into 3D solids.
5. **Opening Integration**: Resolve door positions and cut openings in walls.
6. **Floor Addition**: Construct room floor slabs.
7. **Finalization**: Publish the complete model when all artifacts are available.

## Retrieved Lessons
- **Floor Slabs are Foundational** (dependency-fp11-r02): `build_floor_slabs` must precede `publish` to satisfy the "room floors" requirement.
- **Wall Extrusion and Openings are Critical** (dependency-fp11-r09): `extrude_walls` and `cut_openings` are required to produce `walls_with_openings`.
- **Sequential Processing Matters** (dependency-fp11-r10): `build_wall_footprints` must precede `extrude_walls`, and `resolve_door_positions` must follow `extrude_walls`.
- **Completes the Model Deliverable** (dependency-fp11-r18): Final `publish` requires `walls_with_openings` and `floor_slabs` in inventory.

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to combine `source_sheets` into `assembled_plan`.  
   - Input: `source_sheets`  
   - Output: `assembled_plan`  

2. **Calibrate Mosaic**: Apply `calibrate_mosaic` to the assembled plan.  
   - Input: `assembled_plan`  
   - Output: `metric_mosaic`  

3. **Extract Wall Axes**: Use `extract_wall_axes` to derive wall axes.  
   - Input: `assembled_plan`  
   - Output: `wall_axes`  

4. **Split Intersections**: Apply `split_intersections` to the wall axes.  
   - Input: `wall_axes`  
   - Output: `split_axes`  

5. **Weld Endpoints**: Use `weld_endpoints` to form a continuous wall network.  
   - Input: `split_axes`  
   - Output: `wall_network`  

6. **Build Wall Footprints**: Execute `build_wall_footprints` to create 2D wall outlines.  
   - Input: `wall_network`  
   - Output: `wall_footprints`  

7. **Extrude Walls**: Use `extrude_walls` to generate full-height wall solids.  
   - Input: `wall_footprints`  
   - Output: `wall_solids`  

8. **Resolve Door Positions**: Apply `resolve_door_positions` to locate openings.  
   - Input: `wall_solids`  
   - Output: `door_positions`  

9. **Cut Openings**: Use `cut_openings` to apply door openings to walls.  
   - Input: `wall_solids`, `door_positions`  
   - Output: `walls_with_openings`  

10. **Build Floor Slabs**: Execute `build_floor_slabs` to create room floors.  
    - Input: `assembled_plan`  
    - Output: `floor_slabs`  

11. **Publish Model**: Use `publish` only when `walls_with_openings` and `floor_slabs` are confirmed.  
    - Input: `walls_with_openings`, `floor_slabs`  
    - Output: `complete_model`  

## Cautions
- **Fragment Dependency**: Requires both east and west fragments (`source_sheets`) for stitching.  
- **Calibration Precedence**: Calibrations (`calibrate_mosaic`) must occur before extrusion.  
- **Door Position Dependency**: `resolve_door_positions` requires valid `wall_solids` from `extrude_walls`.  
- **Floor Slab Necessity**: `build_floor_slabs` is mandatory for the `complete_model` deliverable.  
- **Inventory Validation**: Always verify `walls_with_openings` and `floor_slabs` exist before `publish`.  

Current observations and environment feedback always override this skill.