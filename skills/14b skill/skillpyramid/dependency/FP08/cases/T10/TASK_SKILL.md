# Door Position Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates (`door_positions`) by generating prerequisite wall network and room boundary data

## Possible Strategies
1. Generate wall network topology through axis extraction and endpoint welding
2. Identify room boundaries using trace operations
3. Execute resolve_door_positions after prerequisites are complete

## Retrieved Lessons
- dependency-fp08-r07: Requires wall network generation before door position resolution
- dependency-fp08-r11: Door position resolution depends on completed room boundary identification
- dependency-fp08-r14: Wall network processing is prerequisite for door position calculation

## Execution Checklist
1. [Check] Confirm wall_axes and split_axes are available (via extract_wall_axes and split_intersections if needed)
2. [Check] Generate wall_network using weld_endpoints
3. [Check] Generate room_boundaries using trace_rooms
4. [Execute] resolve_door_positions to produce door_positions
5. [Verify] Confirm door_positions in confirmed inventory
6. [Execute] publish when all required outputs are complete

## Cautions
- Must verify wall_network completeness before resolving door positions
- Requires wall_axes and split_axes as prerequisites for wall_network generation
- Cannot proceed without valid room_boundaries for spatial context
- Publication requires confirmed presence of door_positions in inventory

Current observations and environment feedback always override this skill.