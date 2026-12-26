# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated drawing fragments, constructed floor slabs, full-height walls, and scheduled door openings.

## Possible Strategies
1. Construct foundational elements first: build floor slabs and wall footprints
2. Calibrate and stitch east/west fragments into an assembled plan
3. Process wall axes/network and trace room boundaries
4. Resolve door positions using wall network data
5. Cut openings in walls with resolved door coordinates
6. Verify all required outputs before final publication

## Retrieved Lessons
- **Floor Slabs Prerequisite** (dependency-fp11-r02): `build_floor_slabs` must precede `publish` to satisfy complete_model requirements
- **Sequential Processing** (sequential-model-assembly): Wall solids require wall footprints and extrusion; door openings depend on resolved positions
- **Door Position Dependency** (dependency-fp11-r03): Requires calibrated fragments, stitched sheets, and processed wall/room data
- **Construction Before Publication** (dependency-fp11-r19): Structural elements (floors, walls) and their modifications (openings) must be explicitly created

## Execution Checklist
1. **Construct Floor Slabs**  
   - Input: `room_boundaries` (from tracing)  
   - Action: `build_floor_slabs`  
   - Output: `floor_slabs`  

2. **Build Wall Footprints**  
   - Input: `source_sheets` (starting stock)  
   - Action: `build_wall_footprints`  
   - Output: `wall_footprints`  

3. **Calibrate Fragments**  
   - Input: `east_metric` (starting stock)  
   - Action: `calibrate_west_sheet` (to match east_metric)  
   - Output: `west_metric`  

4. **Stitch Sheets**  
   - Input: `east_metric`, `west_metric`  
   - Action: `stitch_sheets`  
   - Output: `assembled_plan`  

5. **Extract Wall Axes**  
   - Input: `assembled_plan`  
   - Action: `extract_wall_axes`  
   - Output: `wall_axes`  

6. **Split Intersections**  
   - Input: `wall_axes`  
   - Action: `split_intersections`  
   - Output: `split_axes`  

7. **Weld Endpoints**  
   - Input: `split_axes`  
   - Action: `weld_endpoints`  
   - Output: `wall_network`  

8. **Trace Rooms**  
   - Input: `wall_network`  
   - Action: `trace_rooms`  
   - Output: `room_boundaries`  

9. **Resolve Door Positions**  
   - Input: `wall_network`, `room_boundaries`  
   - Action: `resolve_door_positions`  
   - Output: `door_positions`  

10. **Extrude Walls**  
    - Input: `wall_footprints`  
    - Action: `extrude_walls`  
    - Output: `wall_solids`  

11. **Cut Openings**  
    - Input: `wall_solids`, `door_positions`  
    - Action: `cut_openings`  
    - Output: `walls_with_openings`  

12. **Final Verification**  
    - Check inventory contains:  
      `floor_slabs`, `walls_with_openings`, `assembled_plan`, `door_positions`  
    - Action: `inspect` (confirm all required_outputs are present)  

13. **Publish Model**  
    - Action: `publish` (only when all artifacts are confirmed in inventory)  

## Cautions
- **Missing Calibration**: Ensure both east/west fragments are calibrated before stitching
- **Dependency Chain**: Omitting any step (e.g., floor slabs) will fail final publication
- **Work Unit Limits**: Monitor remaining work_units (12 available) for optimal sequencing
- **Call Limits**: 14 calls available - prioritize critical steps (build_floor_slabs, extrude_walls, cut_openings) early
- **Irreversible Steps**: Repeating completed processing or using missing inputs will void the workflow

Current observations and environment feedback always override this skill.