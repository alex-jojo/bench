---
name: sequential-wall-door-processing-workflow
description: |
  A high-level abstract skill defining the sequential processing of walls and door openings in model construction.
---

# Sequential Wall/Door Processing Workflow

## Purpose
Provide a structured sequence for building models involving wall construction, room tracing, door positioning, and opening cutting.

## When to Use
When a work order requires sequential processing of wall construction, room tracing, door positioning, and opening cutting to generate a complete model.

## Inputs / Expected Context
- Starting stock outputs like wall axes, wall footprints, and assembled plans.
- Available tools for wall extrusion, room tracing, door resolution, and opening cutting.

## Workflow
1. **Extrude Walls**: Generate full-height wall solids from base structures.
2. **Trace Rooms**: Identify enclosed spaces and their boundaries.
3. **Resolve Door Positions**: Locate scheduled openings in model coordinates.
4. **Cut Openings**: Modify walls to incorporate door positions.
5. **Publish**: Confirm all artifacts (walls_with_openings, door_positions, etc.) are in inventory.

## Verification
- All required outputs (wall_solids, room_boundaries, door_positions, walls_with_openings) must be present in the inventory.
- Final publication is valid only after sequential completion of all steps.

## Constraints / Guardrails
- Each step is single-use and must be executed in order.
- Skipping or repeating steps voids the candidate.
- Inputs must be available for each subsequent operation.

## Output
A complete model with walls and door openings processed through sequential model-building steps.
