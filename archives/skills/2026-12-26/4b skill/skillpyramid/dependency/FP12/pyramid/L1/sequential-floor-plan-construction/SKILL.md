---
name: sequential-floor-plan-construction
description: |
  A standardized workflow for assembling architectural floor plans through sequential wall, room, and opening processing.
---

# Sequential Floor Plan Construction

## Purpose
Establish a reusable procedural schema for building complete architectural floor plans by sequentially processing wall axes, room boundaries, and door openings.

## When to Use
When constructing architectural floor plans requiring spatial relationships between walls, rooms, and door openings.

## Inputs / Expected Context
- Starting stock containing assembled plan and metric mosaic
- Wall axes and network definitions
- Room boundary data
- Wall footprints and solids
- Door opening schedules

## Workflow
1. Extract wall axes and split intersections to define wall network
2. Weld endpoints into coherent wall network
3. Trace room boundaries from wall network
4. Build floor slabs based on room boundaries
5. Extrude walls to create full-height solids
6. Resolve door positions in model coordinates
7. Cut openings in wall solids to create walls_with_openings
8. Publish complete model with all integrated elements

## Verification
- Confirm presence of all required outputs: floor_slabs, walls_with_openings, complete_model
- Validate sequential execution of dependent operations
- Ensure no repeated or skipped critical steps

## Constraints / Guardrails
- Single-use processing for all tools
- Required dependencies must be completed before subsequent steps
- No parallel processing of conflicting operations
- Starting stock must include assembled plan and metric mosaic

## Output
A complete architectural floor plan model with integrated rooms, walls, floor slabs, and door openings, validated through sequential processing.
