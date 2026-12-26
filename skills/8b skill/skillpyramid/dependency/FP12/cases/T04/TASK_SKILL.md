# Wall Openings Preparation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with all scheduled openings cut by extruding wall networks, resolving door positions, and applying openings to wall solids.

## Possible Strategies
1. Extrude the existing wall network into full-height wall solids
2. Resolve door positions using split axes data
3. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **dependency-fp12-r13**: Requires building wall footprints first, but starting stock contains wall_network which may obviate this step
- **dependency-fp12-r18**: Prioritizes axes splitting and network welding, but split_axes is already in starting stock
- **dependency-fp12-r09**: Confirms extrusion and cutting are required for complete model assembly

## Execution Checklist
1. **Verify wall_network integrity** (already in starting stock)
2. **Extrude walls** using `extrude_walls` to create wall_solids
3. **Resolve door positions** using `resolve_door_positions` with split_axes (from starting stock)
4. **Cut openings** using `cut_openings` with wall_solids and door_positions
5. **Confirm** all required outputs (walls_with_openings) are in inventory
6. **Publish** final result using `publish` tool

## Cautions
- Ensure wall_network is properly formed before extrusion
- Confirm split_axes availability for door positioning
- Monitor work_units (12 available) - cutting operation costs 1 work unit
- Verify all prerequisites are met before each step to avoid invalid_action_format receipts

Current observations and environment feedback always override this skill.