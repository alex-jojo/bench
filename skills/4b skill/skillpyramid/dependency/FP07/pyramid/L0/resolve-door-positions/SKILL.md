---
name: resolve-door-positions
description: |
  Locate scheduled door openings in model coordinates using wall axes and room boundaries
---

# Resolve Door Positions

## Purpose
Locate scheduled door openings in model coordinates using wall axes and room boundaries

## When to Use
When precise model-coordinate door positions are required, following the sequence of wall-axis extraction, intersection splitting, network welding, and room boundary tracing

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- split_axes (from split_intersections)
- wall_network (from weld_endpoints)
- room_boundaries (from trace_rooms)

## Workflow
1. Extract wall axes from plan data
2. Split intersection points between wall axes
3. Weld coincident endpoints into continuous wall network
4. Trace room boundaries from wall network
5. Apply resolve_door_positions to locate scheduled openings in model coordinates

## Verification
Confirm door_positions is present in available_outputs after all prerequisite steps are completed

## Constraints / Guardrails
- Requires sequential completion of wall-axis extraction, intersection splitting, and network welding
- Processing is single-use; repeating steps voids the candidate
- Depends on accurate wall network and room boundary data
- Cannot be used without completed wall_axes and room_boundaries

## Output
door_positions (scheduled door openings in model coordinates)
