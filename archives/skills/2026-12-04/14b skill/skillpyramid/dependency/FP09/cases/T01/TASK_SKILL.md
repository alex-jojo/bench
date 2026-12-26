# Model Assembly with Structural Elements  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Complete structural model with floors and walls containing scheduled door openings from source sheets  

## Possible Strategies  
1. Assemble source sheets into a unified plan  
2. Extract and process wall axes into network  
3. Build floors and walls in sequence  
4. Resolve door positions before cutting openings  
5. Calibrate final components before publication  

## Retrieved Lessons  
- Reuse structural base preparation when available (dependency-fp09-r09)  
- Extrude walls before cutting openings to maintain integrity (dependency-fp09-r04)  
- Complete floor slabs before final model publication (dependency-fp09-r03)  

## Execution Checklist  
1. Confirm source_sheets in starting_stock  
2. Use **stitch_sheets** to create **assembled_plan**  
3. Use **extract_wall_axes** to generate **wall_axes** from **assembled_plan**  
4. Use **weld_endpoints** to create **wall_network** from **wall_axes**  
5. Use **extrude_walls** with **wall_network** to produce **wall_solids**  
6. Use **resolve_door_positions** to map scheduled openings and generate **door_positions**  
7. Use **cut_openings** on **wall_solids** with **door_positions** to create **walls_with_openings**  
8. Use **build_floor_slabs** to generate **floor_slabs**  
9. Verify **floor_slabs** and **walls_with_openings** are in inventory  
10. Use **publish** when **complete_model** requirements are met  

## Cautions  
- Never repeat completed operations (inventory tracking required)  
- Must maintain processing order: extrude walls before cutting openings  
- Verify work_units availability before processing  
- Use **inspect** tool if inventory status is unclear  

Current observations and environment feedback always override this skill.