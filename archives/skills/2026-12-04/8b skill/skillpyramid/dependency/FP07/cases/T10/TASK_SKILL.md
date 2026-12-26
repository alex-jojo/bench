# Door Position Resolution with Wall Network Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by preparing a wall network infrastructure from fragmented plans, ensuring alignment with architectural elements through calibrated axes and topology.

## Possible Strategies
1. **Assemble Fragments**: Stitch fragmented source sheets into a unified plan (`assembled_plan`).  
2. **Extract Axes**: Derive wall axes from the plan (`wall_axes`).  
3. **Split Intersections**: Break axes at crossings to define precise segments (`split_axes`).  
4. **Weld Network**: Join endpoints into a continuous wall network (`wall_network`).  
5. **Resolve Positions**: Use the network topology to locate door openings in model coordinates (`door_positions`).  

## Retrieved Lessons
- **Wall Network Preparation**: Critical for defining room boundaries and alignment (from `dependency-fp07-r07`, `dependency-fp07-r03`).  
- **Sequential Dependencies**: Must follow `stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints` to ensure valid network topology (from `dependency-fp07-r10`, `dependency-fp07-r06`).  
- **Direct Resolution**: `resolve_door_positions` requires a pre-prepared wall network and assembled plan (from `dependency-fp07-r11`, `dependency-fp07-r04`).  

## Execution Checklist
- **Confirm Inputs**:  
  - `source_sheets` (starting stock) must be present.  
  - No prior `door_positions` or `walls_with_openings` in inventory.  
- **Step 1: Assemble Plan**  
  - Use `stitch_sheets` to produce `assembled_plan`.  
  - Verify `assembled_plan` is in inventory.  
- **Step 2: Extract Axes**  
  - Run `extract_wall_axes` to generate `wall_axes`.  
  - Confirm `wall_axes` availability.  
- **Step 3: Split Intersections**  
  - Execute `split_intersections` for `split_axes`.  
  - Ensure `split_axes` is present.  
- **Step 4: Weld Network**  
  - Apply `weld_endpoints` to create `wall_network`.  
  - Validate `wall_network` in inventory.  
- **Step 5: Resolve Positions**  
  - Run `resolve_door_positions` to produce `door_positions`.  
  - Check `door_positions` availability.  
- **Finalize**:  
  - Use `publish` to submit `door_positions` once confirmed.  

## Cautions
- **Prerequisite Order**: Skipping any step (e.g., omitting `split_intersections`) voids the wall network.  
- **Resource Limits**: Ensure sufficient work units (12 available) for extrusion or welding if needed.  
- **No Redundancy**: Cannot reuse `resolve_door_positions` after `walls_with_openings` is created.  
- **Inventory Checks**: Always verify outputs before proceeding to avoid invalid_action_format errors.  

Current observations and environment feedback always override this skill.