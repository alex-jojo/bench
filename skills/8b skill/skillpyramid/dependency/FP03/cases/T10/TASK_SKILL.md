# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates from architectural source sheets through sequential processing of wall networks and openings.

## Possible Strategies
1. Assemble source sheets into a coherent plan
2. Calibrate fragments for metric alignment
3. Extract and process wall axes
4. Create wall network and solids
5. Resolve door positions using wall geometry

## Retrieved Lessons
- **Sequential Processing**: Must follow wall network creation → wall solids → door resolution (from dependency-fp03-r09)
- **Calibration Dependency**: Requires east/west sheet calibration and mosaic registration (from complete-architectural-model-assembly)
- **Critical Path**: Wall extrusion precedes door position resolution (from dependency-fp03-r14)

## Execution Checklist
1. **Assemble Plan**: Use `stitch_sheets` to register source_sheets into `assembled_plan`  
   - Required input: source_sheets  
   - Output: assembled_plan  

2. **Calibrate Fragments**:  
   - Calibrate east/west sheets: `calibrate_east_sheet` → `east_metric`, `calibrate_west_sheet` → `west_metric`  
   - Register calibrated fragments: `calibrate_mosaic` → `metric_mosaic`  

3. **Extract Wall Axes**:  
   - Use `extract_wall_axes` → `wall_axes`  
   - Split intersections: `split_intersections` → `split_axes`  
   - Weld endpoints: `weld_endpoints` → `wall_network`  

4. **Extrude Walls**:  
   - Generate wall solids: `extrude_walls` → `wall_solids`  

5. **Resolve Door Positions**:  
   - Locate openings: `resolve_door_positions` → `door_positions`  
   - Required input: `wall_solids` from step 4  

6. **Final Publication**:  
   - Use `publish` to deliver `door_positions`  
   - Required input: `door_positions` from step 5  

## Cautions
- Missing any prerequisite output (e.g., `wall_network`, `wall_solids`) will block door resolution
- Cannot repeat completed processing or use missing inputs
- Requires 12 work units (12 available) and 14 calls (14 available)
- Publication only succeeds when all required outputs are in `available_outputs`