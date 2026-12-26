# Wall Openings with Extrusion Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls_with_openings by sequentially extruding wall footprints into solids, resolving door positions, and cutting openings using calibrated plan fragments.

## Possible Strategies
1. Verify wall_solids existence via inspect
2. Extrude wall footprints to create full-height solids
3. Resolve door positions using wall network and room boundaries
4. Cut openings in wall solids with resolved door positions

## Retrieved Lessons
- **dependency-fp07-r06**: Requires split_intersections → weld_endpoints → build_wall_footprints → extrude_walls sequence to form wall_network and wall_solids
- **sequential-processing-complete-model-assembly**: Must resolve door positions (resolve_door_positions) before cutting openings (cut_openings)
- **dependency-fp07-r09**: Wall_solids is prerequisite for cut_openings; wall_network alone cannot produce wall_solids

## Execution Checklist
- [ ] **inspect** to confirm wall_solids exists in inventory
- [ ] If wall_solids missing: 
  - [ ] **build_wall_footprints** (requires wall_network from split_intersections/weld_endpoints)
  - [ ] **extrude_walls** to generate wall_solids
- [ ] **trace_rooms** to establish room_boundaries
- [ ] **resolve_door_positions** using wall_network and room_boundaries
- [ ] **cut_openings** with wall_solids and door_positions
- [ ] **publish** when walls_with_openings is confirmed in inventory

## Cautions
- Missing wall_solids or door_positions will block final cut operation
- Starting stock includes split_axes/wall_axes but requires explicit build_wall_footprints before extrusion
- Ensure wall_network is complete before resolving door positions
- Publication fails without walls_with_openings in inventory

Current observations and environment feedback always override this skill.