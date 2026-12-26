# Door Position Resolution Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` in model coordinates by sequentially assembling architectural data, resolving wall networks, and applying door-position logic.

## Possible Strategies
1. Assemble east/west metric sheets into a common frame using `stitch_sheets`
2. Extract wall axes from the assembled plan with `extract_wall_axes`
3. Split axes at intersections using `split_intersections`
4. Weld endpoints into a continuous wall network with `weld_endpoints`
5. Trace room boundaries using `trace_rooms`
6. Extrude 2D footprints into 3D wall solids with `extrude_walls`
7. Resolve door positions in model coordinates using `resolve_door_positions`

## Retrieved Lessons
- **Mandatory Step**: `resolve_door_positions` is required to produce the deliverable; its absence causes publication rejection (dependency-fp03-r06)
- **Dependency Chain**: Wall network preparation (`extract_wall_axes` → `split_intersections` → `weld_endpoints`) is prerequisite for door position resolution (dependency-fp03-r11)
- **Critical Path**: Structural elements (`extrude_walls`) must precede door resolution (dependency-fp03-r09)

## Execution Checklist
- Confirm `assembled_plan` exists (from `stitch_sheets`)  
- Verify `wall_axes` is available (from `extract_wall_axes`)  
- Ensure `split_axes` is present (from `split_intersections`)  
- Check `wall_network` is complete (from `weld_endpoints`)  
- Validate `room_boundaries` exist (from `trace_rooms`)  
- Confirm `wall_solids` are ready (from `extrude_walls`)  
- Execute `resolve_door_positions` when all prerequisites are met  
- Use `publish` only when `door_positions` is confirmed in inventory

## Cautions
- Missing any prerequisite step (e.g., `wall_network`) voids the candidate  
- Do not repeat `resolve_door_positions` after initial execution  
- Ensure all required outputs (`wall_network`, `room_boundaries`, `wall_solids`) are present before resolving door positions  
- Publication fails if `door_positions` is not in inventory  

Current observations and environment feedback always override this skill.