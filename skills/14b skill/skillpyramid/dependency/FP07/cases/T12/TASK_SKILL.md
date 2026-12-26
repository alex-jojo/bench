# Floor-Plan Model Assembly Pipeline  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Construct a complete floor-plan model (room floors + walls with scheduled door openings) by reusing preprocessed wall networks, room boundaries, and door positions.  

## Possible Strategies  
1. Reuse existing wall network and room boundary artifacts from starting_stock  
2. Extrude walls into solids for opening operations  
3. Cut scheduled door openings using prelocated positions  
4. Construct room floor slabs based on room boundaries  
5. Confirm all required outputs are assembled before submission  

## Retrieved Lessons  
- **wall-network-and-room-boundary-processing-pipeline**: Confirmed room_boundaries are already available in starting_stock, bypassing need for reprocessing  
- **dependency-fp07-r10**: Validated sequence: extrude_walls → cut_openings → build_floor_slabs → publish  
- **dependency-fp07-r16**: Requires floor_slabs and walls_with_openings in inventory for submission  

## Execution Checklist  
1. **Verify prerequisites**: Confirm wall_footprints, room_boundaries, and door_positions are present in starting_stock  
2. **Generate wall solids**: Use `extrude_walls` (requires wall_footprints) → produces wall_solids  
3. **Cut door openings**: Use `cut_openings` (requires wall_solids and door_positions) → produces walls_with_openings  
4. **Build floor slabs**: Use `build_floor_slabs` (requires room_boundaries) → produces floor_slabs  
5. **Final verification**: Ensure floor_slabs, walls_with_openings, and assembled_plan are in confirmed inventory  
6. **Submit model**: Use `publish` when all required outputs are present  

## Cautions  
- Do not reprocess wall_network or room_boundaries - they are already available in starting_stock  
- Avoid recalibrating east/west sheets - metric sheets are already present  
- Ensure no duplicate processing of wall_footprints or door_positions  
- Confirm work_units ≥ 2 (extrude_walls + cut_openings + build_floor_slabs) before execution  

Current observations and environment feedback always override this skill.