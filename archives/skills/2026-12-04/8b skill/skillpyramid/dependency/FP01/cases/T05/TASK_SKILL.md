# Wall Openings Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Orchestrate the sequential processing of wall footprints, extrusion, door positioning, and cutting to deliver walls_with_openings from available outputs.

## Possible Strategies
1. **Wall Network Construction**: Use `split_axes` (from starting stock) to weld endpoints into a coherent wall network.
2. **Wall Footprints & Extrusion**: Build wall footprints and extrude them into full-height wall solids.
3. **Door Positioning**: Resolve door positions using wall solids to schedule openings.
4. **Cut Openings**: Apply scheduled door positions to cut openings in wall solids.

## Retrieved Lessons
- **dependency-fp01-r14**: Requires sequential processing of wall axes, intersections, endpoints, footprints, extrusion, and cutting.
- **dependency-fp01-r11**: Emphasizes that `extrude_walls` must precede `cut_openings` to generate required wall solids.
- **dependency-fp01-r05**: Validates the workflow of `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`.

## Execution Checklist
1. **Verify Wall Network**:  
   - Check if `split_axes` (from starting stock) is available.  
   - Execute `weld_endpoints` to produce `wall_network`.  

2. **Build Wall Footprints**:  
   - Use `wall_network` as input.  
   - Execute `build_wall_footprints` to produce `wall_footprints`.  

3. **Extrude Walls**:  
   - Use `wall_footprints` as input.  
   - Execute `extrude_walls` to produce `wall_solids`.  

4. **Resolve Door Positions**:  
   - Use `wall_solids` as input.  
   - Execute `resolve_door_positions` to produce `door_positions`.  

5. **Cut Openings**:  
   - Use `wall_solids` and `door_positions` as inputs.  
   - Execute `cut_openings` to produce `walls_with_openings`.  

6. **Final Submission**:  
   - Confirm `walls_with_openings` is in inventory.  
   - Execute `publish` to deliver the output.  

## Cautions
- Missing `wall_network` or `wall_solids` will block progress. Ensure all prior steps complete successfully.  
- Do not skip `resolve_door_positions`—it is required for accurate opening scheduling.  
- Use `inspect` after each step to verify intermediate outputs (e.g., `wall_network`, `wall_solids`).  
- If `walls_with_openings` is already in inventory, skip steps 1–5 and proceed to submission.  

Current observations and environment feedback always override this skill.