# Wall Model with Openings Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate a structural wall model with scheduled openings (doors/windows) by assembling wall solids and integrating plan data.  

## Possible Strategies  
1. **Structural Assembly**: Use `extrude_walls` to generate full-height wall solids from existing wall network data.  
2. **Functional Integration**: Resolve door positions in model coordinates using `resolve_door_positions`, then cut openings in wall solids via `cut_openings`.  
3. **Verification**: Confirm `walls_with_openings` is in inventory before final submission.  

## Retrieved Lessons  
- **floor-plan-model-assembly-schema** confirms `cut_openings` requires both `wall_solids` (from `extrude_walls`) and `door_positions` (from `resolve_door_positions`).  
- **dependency-fp04-r02** emphasizes that `cut_openings` must be executed *after* `resolve_door_positions` and `extrude_walls`.  
- **dependency-fp04-r10** validates the sequence: `extrude_walls` → `resolve_door_positions` → `cut_openings` ensures correct output generation.  

## Execution Checklist  
1. **Generate Wall Solids**: Use `extrude_walls` to create `wall_solids` from existing wall network data (already in starting_stock).  
2. **Resolve Door Positions**: Execute `resolve_door_positions` to map openings to model coordinates (requires `assembled_plan` and `metric_mosaic` from starting_stock).  
3. **Cut Openings**: Run `cut_openings` with inputs `wall_solids` (from step 1) and `door_positions` (from step 2) to produce `walls_with_openings`.  
4. **Verify Inventory**: Use `inspect` to confirm `walls_with_openings` is present in confirmed inventory.  
5. **Submit**: Call `publish` only when all prerequisites are satisfied.  

## Cautions  
- Do not repeat completed operations (e.g., `weld_endpoints` or `trace_rooms` are not needed here as `wall_network` is in starting_stock).  
- Ensure `extrude_walls` completes before `resolve_door_positions` (door positioning depends on wall solids).  
- Avoid publishing without confirming `walls_with_openings` in inventory (submission will fail otherwise).  

Current observations and environment feedback always override this skill.