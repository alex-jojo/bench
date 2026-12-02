

### Skill: **Floor-Plan Assembly and Component Generation**

#### **Supported Rules**  
1. **Calibration and Stitching**  
   - If `east_metric` and `west_metric` are in the starting stock, calibrate both sheets and stitch them to produce `assembled_plan`.  
   - *Applicability*: Required for all tasks involving wall axes, door positions, or floor slabs.  
   - *Counterexample*: Trajectory R03 failed because it skipped calibrating west sheet, leading to missing `west_metric`.  

2. **Wall Network Construction**  
   - After stitching, extract wall axes, split intersections, and weld endpoints to create `wall_network`.  
   - *Applicability*: Mandatory for tasks requiring walls (e.g., `walls_with_openings`, `floor_slabs`).  
   - *Counterexample*: R04 failed due to missing `room_boundaries` before building floor slabs.  

3. **Task-Specific Chains**  
   - **Door Positions**:  
     - After `wall_network`, resolve door positions (`door_positions`).  
     - *Success*: R01, R05, R14.  
     - *Failure*: R07 skipped resolving doors, leading to rejection.  
   - **Floor Slabs**:  
     - After `wall_network`, trace rooms (`room_boundaries`) and build floor slabs.  
     - *Success*: R02, R12, R20.  
     - *Failure*: R06 skipped tracing rooms, causing rejection.  
   - **Walls with Openings**:  
     - After `wall_network`, build wall footprints, extrude walls, resolve doors, and cut openings.  
     - *Success*: R05, R10, R18.  
     - *Failure*: R03 omitted extruding walls, leading to incomplete outputs.  

4. **Publication Check**  
   - Only publish when all required outputs (e.g., `door_positions`, `floor_slabs`, `walls_with_openings`) are present.  
   - *Success*: R01, R05, R10.  
   - *Failure*: R03, R04, R07 failed due to missing dependencies.  

#### **Unresolved Cases**  
- **Missing Starting Stock**: Trajectories like R11 and R17 failed because they lacked `west_metric` or `east_metric`, requiring calibration steps that were skipped.  
- **Order of Operations**: Some tasks (e.g., `complete_model`) require parallel steps (floor slabs + walls with openings), but dependencies may not be explicitly checked.  
- **Tool Redundancy**: Tools like `calibrate_mosaic` are unused in successful trajectories, suggesting they are irrelevant to the instance’s workflow.  

#### **Key Observations**  
- **Consistency**: All successful workflows follow the sequence: `calibrate → stitch → extract axes → split → weld → task-specific steps → publish`.  
- **Critical Dependencies**: Missing intermediate outputs (e.g., `room_boundaries`, `wall_footprints`) directly cause failures.  
- **Tool Reuse**: Tools like `split_intersections` and `weld_endpoints` are universally required for wall network construction.  

This skill ensures minimal calls by prioritizing required steps and validating dependencies before publication. Unresolved cases (e.g., missing stock or tool redundancy) require explicit checks in future tasks.