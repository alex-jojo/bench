# Door Position Resolution Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates (`door_positions`) by assembling drawing fragments, calibrating metrics, and processing wall networks  

## Possible Strategies  
1. Assemble source_sheets into a unified plan  
2. Calibrate fragments for metric alignment  
3. Process wall axes into a connected network  
4. Resolve door positions using scheduled openings  

## Retrieved Lessons  
- **dependency-fp01-r16** confirms that `resolve_door_positions` must follow plan preparation to use the resulting `wall_network`  
- **dependency-fp01-r13** validates that wall footprints and network formation are prerequisites for door positioning  
- **dependency-fp01-r08** emphasizes inventory checks for `door_positions` and resource constraints  

## Execution Checklist  
1. **Inspect** available_outputs to confirm starting_stock contains source_sheets  
2. **Stitch_sheets** to produce assembled_plan (if not already present)  
3. **Calibrate_east_sheet** and **calibrate_west_sheet** to generate east_metric/west_metric  
4. **Extract_wall_axes** to produce wall_axes  
5. **Split_intersections** to produce split_axes  
6. **Weld_endpoints** to form wall_network  
7. **Trace_rooms** to generate room_boundaries  
8. **Resolve_door_positions** to produce door_positions  
9. **Publish** only when door_positions is confirmed in inventory  

## Cautions  
- Avoid repeating operations like stitch_sheets if assembled_plan already exists  
- Verify wall_network validity before resolving door positions  
- Ensure work_units and remaining_calls suffice for all steps  
- Do not skip plan-preparation steps even if partial outputs exist  

Current observations and environment feedback always override this skill.