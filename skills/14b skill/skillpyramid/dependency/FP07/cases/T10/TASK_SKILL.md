# Resolve Door Positions Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver door positions in model coordinates from source sheets following assembly and calibration workflows  

## Possible Strategies  
1. Check inventory for assembled_plan and calibrated metrics  
2. Assemble source sheets if not already registered  
3. Calibrate east/west fragments if metrics missing  
4. Resolve door positions using model coordinate system  
5. Verify output in inventory before publication  

## Retrieved Lessons  
- From dependency-fp07-r14: Door position resolution must precede any opening cutting operations  
- From model-assembly-coordination: Always verify inventory state before processing to avoid redundant work  
- From dependency-fp07-r10: Source sheet registration requires stitch_sheets before calibration  

## Execution Checklist  
1. [Inspect] Check available_outputs for assembled_plan, east_metric, west_metric  
2. If source_sheets exist but assembled_plan missing:  
   - Use stitch_sheets to register fragments  
3. If calibration metrics missing:  
   - Calibrate east_sheet and west_sheet  
4. Use resolve_door_positions to locate openings in model coordinates  
5. [Inspect] Confirm door_positions in inventory  
6. Use publish when all required_output is confirmed  

## Cautions  
- Do not repeat calibrate_east_sheet/west_sheet if metrics already exist  
- Never cut openings (cut_openings) before resolving door positions  
- Verify starting_stock contains source_sheets before assembly  
- Processing is single-use: repeating operations voids the work order  

Current observations and environment feedback always override this skill.