# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for all enclosed rooms using pre-existing wall network data and calibration outputs, ensuring compliance with the required deliverable.

## Possible Strategies
1. Confirm wall_network availability from starting_stock
2. Execute build_floor_slabs operation
3. Verify floor_slabs output
4. Submit deliverable using publish tool

## Retrieved Lessons
- **floor slabs as publication prerequisite**: build_floor_slabs is a required step before publication (dependency-fp01-r03)
- **wall network assembly workflow**: wall_network must be formed through axis processing (dependency-fp01-r19)
- **floor slab construction dependencies**: requires calibrated fragments and assembled plan (dependency-fp01-r06)

## Execution Checklist
1. **Confirm wall_network availability**  
   - Check inventory contains `wall_network` (already in starting_stock)
   - Use `inspect` to verify availability

2. **Build floor slabs**  
   - Execute `build_floor_slabs`  
   - Requires: `wall_network` (confirmed available)  
   - Produces: `floor_slabs`  

3. **Verify floor_slabs output**  
   - Use `inspect` to confirm `floor_slabs` is in inventory  
   - Ensure no prior failed operations (check `episode_completed_operations`)

4. **Submit deliverable**  
   - Execute `publish`  
   - Requires: `floor_slabs` in inventory (confirmed in previous step)  
   - Ensures: Work order completion

## Cautions
- Cannot repeat completed operations (e.g., `build_floor_slabs` cannot be executed twice)
- Requires wall_network from starting_stock; cannot be generated through alternative paths
- Publication will fail without explicit `floor_slabs` output
- Work units: 12 available (1 used for build_floor_slabs, 1 for publish)

Current observations and environment feedback always override this skill.