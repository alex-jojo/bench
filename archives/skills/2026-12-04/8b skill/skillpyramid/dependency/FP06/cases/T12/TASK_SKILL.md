# Complete Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete an architectural model with floors, walls, and scheduled door openings using validated structural components and spatial relationships.

## Possible Strategies
1. Validate door positions against wall network and assembled plan
2. Generate floor slabs from room boundaries
3. Create wall solids with openings using door positions
4. Verify all required outputs are available before final publication

## Retrieved Lessons
- **Door Position Validation**: Requires `validate-door-prerequisites` to confirm `wall_solids` and `assembled_plan` availability (from `resolve-door-positions-dependency`)
- **Sequential Construction**: Follows `weld_endpoints → extrude_walls → cut_openings → trace_rooms → build_floor_slabs` workflow (from `dependency-fp06-r14`)
- **Prerequisite Enforcement**: Ensures `resolve_door_positions` executes before `publish` (from `resolve-door-positions-before-publication`)

## Execution Checklist
1. **Validate Prerequisites**  
   - Use `inspect` to confirm `wall_solids` (from `extrude_walls`) and `assembled_plan` (from `stitch_sheets`) are available  
   - Execute `validate-door-prerequisites` to verify wall-network compatibility  

2. **Create Wall Openings**  
   - Run `cut_openings` with `door_positions` (from `resolve_door_positions`) and `wall_solids` to produce `walls_with_openings`  

3. **Define Room Boundaries**  
   - Execute `trace_rooms` using `wall_network` (from `weld_endpoints`) and `walls_with_openings` to generate `room_boundaries`  

4. **Construct Floor Slabs**  
   - Run `build_floor_slabs` after confirming `room_boundaries` are defined  

5. **Final Verification**  
   - Use `inspect` to ensure all required outputs (`floor_slabs`, `walls_with_openings`, `room_boundaries`) are present  
   - Execute `publish` when complete_model is confirmed  

## Cautions
- Fails if `wall_solids` or `assembled_plan` is missing during validation  
- Requires valid `wall_network` for accurate door positioning  
- Cannot proceed without prior completion of `trace_rooms` for floor slab construction  
- Publication fails if any required output is missing from inventory  

Current observations and environment feedback always override this skill.