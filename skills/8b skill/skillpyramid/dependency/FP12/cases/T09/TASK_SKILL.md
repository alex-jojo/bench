# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete floor-plan model with resolved door openings by integrating floor slabs, walls with openings, and assembled plan artifacts.

## Possible Strategies
1. Resolve door positions from assembled_plan using resolve-door-positions
2. Extrude walls to full height (wall_solids)
3. Cut openings in walls using resolved door positions
4. Build room floor slabs from room boundaries
5. Verify all required outputs are available before publication

## Retrieved Lessons
- Use resolve-door-positions as prerequisite for openings (dependency-fp12-r12)
- Extrude walls and cut openings with resolved positions (dependency-fp12-r09)
- Reuse door position resolution across operations (dependency-fp12-r20)
- Ensure wall network completeness before room boundary tracing (dependency-fp12-r03)
- Mandatory step for door openings requires cut_openings after resolve_door_positions (dependency-fp12-r17)

## Execution Checklist
1. **Inspect** available_outputs to confirm assembled_plan and source_sheets are present
2. **Resolve door positions** using resolve-door-positions (requires wall_network)
3. **Extrude walls** to generate wall_solids from wall_footprints
4. **Cut openings** in wall_solids using door_positions to produce walls_with_openings
5. **Build floor slabs** using room_boundaries from traced rooms
6. **Verify** all required outputs (floor_slabs, walls_with_openings, assembled_plan) are in available_outputs
7. **Publish** complete_model when all prerequisites are met

## Cautions
- Do not repeat completed operations (e.g., recalibrating sheets)
- Ensure wall_network is complete before resolving door positions
- Verify all required outputs are present before final publication
- Avoid missing inputs like door_positions or wall_solids which would prevent openings
- The assembled_plan and metric_mosaic in starting_stock are prerequisites, not modified outputs

Current observations and environment feedback always override this skill.