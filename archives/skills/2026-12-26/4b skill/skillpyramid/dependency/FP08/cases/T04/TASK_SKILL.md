# Cut Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute sequential processing to cut scheduled openings in walls, generating the required deliverable `walls_with_openings` by ensuring wall_solids and door_positions are available through appropriate toolchain steps.

## Possible Strategies
1. **Inspect inventory** to confirm availability of `wall_solids` and `door_positions`.  
2. **Extrude walls** (`extrude_walls`) if `wall_solids` are missing, using `wall_network` from starting_stock.  
3. **Resolve door positions** (`resolve_door_positions`) if `door_positions` are missing, leveraging `wall_axes` and `split_axes` from starting_stock.  
4. **Execute `cut_openings`** to modify wall_solids with door_positions, producing `walls_with_openings`.  
5. **Publish** once `walls_with_openings` is confirmed in `available_outputs`.

## Retrieved Lessons
- **floor-plan-sequential-construction**: Enforces ordered processing of wall/room components (e.g., weld endpoints → extrude walls → resolve doors → cut openings).  
- **dependency-fp08-r06**: Emphasizes that `cut_openings` must follow wall structure definition (wall_solids) and door positioning.  
- **dependency-fp08-r16**: Validates that downstream steps (e.g., `trace_rooms`, `build_floor_slabs`) depend on intermediate artifacts like `wall_solids` and `door_positions`.  

## Execution Checklist
- **Inspect** to confirm `wall_solids` and `door_positions` are available.  
- If `wall_solids` are missing:  
  - **Extrude walls** using `wall_network` (from starting_stock) to generate `wall_solids`.  
- If `door_positions` are missing:  
  - **Resolve door positions** using `wall_axes` and `split_axes` (from starting_stock) to generate `door_positions`.  
- **Cut openings** with `cut_openings` to produce `walls_with_openings`.  
- **Publish** only when `walls_with_openings` is confirmed in `available_outputs`.  

## Cautions
- Do not repeat processing steps (e.g., re-extrude walls after `wall_solids` is already generated).  
- Ensure all inputs for `cut_openings` (e.g., `wall_solids`, `door_positions`) are present before execution.  
- Single-use processing: Once `cut_openings` is applied, it cannot be repeated.  
- If `inspect` reveals missing prerequisites (e.g., `wall_network`), infer earlier steps from starting_stock (e.g., `weld_endpoints` may be required).  

Current observations and environment feedback always override this skill.