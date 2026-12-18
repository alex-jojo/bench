# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates by sequentially processing drawing fragments, forming wall networks, and explicitly resolving door placements.

## Possible Strategies
1. Assemble fragmented drawings into a unified plan
2. Calibrate fragments for metric alignment
3. Extract and refine wall axes
4. Form a cohesive wall network
5. Resolve door positions using network geometry

## Retrieved Lessons
- **Wall network formation** (`wall_network`) is prerequisite for door position resolution (dependency-fp05-r01)
- **Explicit tool use** is required for door positions (`resolve_door_positions` produces the only valid output) (dependency-fp05-r05)
- **Sequential processing** ensures all dependencies are met before resolving door positions (dependency-fp05-r09)

## Execution Checklist
- Confirm `assembled_plan` exists through `stitch_sheets`  
- Verify `east_metric` and `west_metric` via `calibrate_east_sheet`/`calibrate_west_sheet`  
- Extract wall axes using `extract_wall_axes`  
- Split axes at intersections with `split_intersections`  
- Weld endpoints into network with `weld_endpoints`  
- Resolve door positions using `resolve_door_positions`  
- Inspect inventory to confirm `door_positions` is present  
- Publish deliverable using `publish` when all requirements are met  

## Cautions
- Missing any prerequisite output (e.g., `wall_network`) blocks door resolution  
- Repeating steps or using unsupported inputs voids the candidate  
- `resolve_door_positions` must be called explicitly - it cannot be inferred  
- Starting stock contains `source_sheets` but requires stitching before calibration  

Current observations and environment feedback always override this skill.