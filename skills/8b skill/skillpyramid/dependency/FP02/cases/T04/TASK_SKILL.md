# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `walls_with_openings` through a validated sequence of wall construction and opening integration.

## Possible Strategies
1. **Build wall footprints** (`build_wall_footprints`) to generate `wall_footprints`.  
2. **Extrude walls** (`extrude_walls`) using `wall_footprints` to create `wall_solids`.  
3. **Resolve door positions** (`resolve_door_positions`) using `split_axes` and `wall_network` from starting stock to determine `door_positions`.  
4. **Cut openings** (`cut_openings`) using `wall_solids` and `door_positions` to produce `walls_with_openings`.  

## Retrieved Lessons
- **Dependency on axis splitting**: `split_axes` (from starting stock) is critical for resolving door positions.  
- **Wall network requirement**: `wall_network` (from starting stock) is mandatory for door position calculations.  
- **Sequential execution**: Steps must follow order to avoid irreversible failures (e.g., missing `wall_solids` voids `cut_openings`).  

## Execution Checklist
- **Confirm inputs**: Ensure `split_axes`, `wall_network`, and `wall_footprints` (generated via `build_wall_footprints`) are available.  
- **Execute `build_wall_footprints`**: Generate `wall_footprints` if not present.  
- **Run `extrude_walls`**: Use `wall_footprints` to create `wall_solids`.  
- **Validate `resolve_door_positions`**: Confirm `split_axes` and `wall_network` are in inventory.  
- **Perform `cut_openings`**: Use `wall_solids` and `door_positions` to produce `walls_with_openings`.  
- **Submit via `publish`**: Only when `walls_with_openings` is confirmed in inventory.  

## Cautions
- **Irreversible failure**: Missing `wall_solids` or `door_positions` invalidates the sequence.  
- **No shortcuts**: Skipping `build_wall_footprints` or `extrude_walls` prevents `cut_openings`.  
- **Input dependency**: `split_axes` and `wall_network` from starting stock are non-negotiable.  
- **No parallel steps**: Reordering (e.g., cutting before extrusion) causes voids.  

Current observations and environment feedback always override this skill.