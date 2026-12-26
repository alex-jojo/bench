# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by leveraging existing wall network data and plan alignment to locate openings in model coordinates.

## Possible Strategies
1. Confirm availability of required inputs (`assembled_plan`, `wall_network`, `room_boundaries`)  
2. Execute `resolve_door_positions` to generate `door_positions`  
3. Validate output completeness  
4. Submit final deliverable using `publish`

## Retrieved Lessons
- **dependency-fp03-r03**: Requires `assembled_plan`, `wall_network`, and `room_boundaries` for positional context  
- **dependency-fp03-r11**: Wall network (`wall_network`) provides spatial framework for door alignment  
- **dependency-fp03-r15**: `resolve_door_positions` must precede `publish` to ensure deliverable readiness  

## Execution Checklist
- **Check inventory for `room_boundaries`**:  
  - If missing, execute `trace_rooms` to generate boundaries (critical for spatial constraints)  
- **Verify `assembled_plan` and `wall_network` presence**:  
  - These are prerequisites for coordinate alignment (already in starting stock)  
- **Execute `resolve_door_positions`**:  
  - Uses wall network and plan data to locate openings in model coordinates  
- **Confirm `door_positions` generation**:  
  - Validate output completeness before final submission  
- **Publish deliverable**:  
  - Use `publish` only when `door_positions` is confirmed in inventory  

## Cautions
- **Missing `room_boundaries`**: Triggers failure unless `trace_rooms` is executed first  
- **Redundant processing**: Avoid repeating `resolve_door_positions` after `door_positions` is generated  
- **Inventory dependency**: Requires `assembled_plan` and `wall_network` to be present (already satisfied by starting stock)  
- **Submission timing**: `publish` must wait for explicit confirmation of `door_positions` in inventory  

Current observations and environment feedback always override this skill.