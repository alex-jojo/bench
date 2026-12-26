# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms from a pre-assembled plan with existing calibration metrics

## Possible Strategies
1. Use pre-assembled plan data to extract wall geometry
2. Process wall axes and intersections to form a connected network
3. Identify room boundaries from the wall network
4. Generate floor slabs based on room definitions
5. Verify output completeness before submission

## Retrieved Lessons
- From dependency-fp09-r11: Room boundary identification is a prerequisite for floor slab generation
- From dependency-fp09-r20: Output verification requires confirming floor_slabs in inventory
- From model-assembly-structural-workflow: Wall network construction must precede room boundary tracing

## Execution Checklist
1. Check if wall_network exists in inventory:
   - If not, execute: extract_wall_axes → split_intersections → weld_endpoints
2. Execute trace_rooms to generate room_boundaries
3. Execute build_floor_slabs using room_boundaries
4. Verify floor_slabs is in confirmed inventory
5. Use publish when all required artifacts are present

## Cautions
- Do not repeat operations already in starting_stock (e.g., stitch_sheets, calibrate_east_sheet)
- Ensure wall_network is generated before tracing rooms
- Validate room_boundaries exist before executing build_floor_slabs
- Publication requires floor_slabs to be confirmed in inventory

Current observations and environment feedback always override this skill.