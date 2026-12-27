---
name: floor-plan-construction-pattern-workflow
description: |
  A canonical skill for iterative floor plan development, combining fragment calibration, axis processing, wall construction, and deliverable validation through sequential processing.
---

# Floor Plan Construction Pattern-Workflow

## Purpose
Provides a structured approach for creating floor plans through sequential calibration, axis processing, wall construction, and final validation.

## When to Use
For tasks requiring floor plan development involving fragment calibration, wall network creation, room tracing, and deliverable validation.

## Inputs / Expected Context
- Starting stock fragments (east/west sheets)
- Required outputs (floor slabs, walls with openings, door positions)
- Calibration tools (fragment-specific calibrations)
- Axis processing tools (splitting, welding)
- Wall construction tools (extrusion, cutting)
- Publication tools

## Workflow
1. **Calibration**: Align fragments (east/west sheets) using fragment-specific calibrations.
2. **Stitching**: Combine fragments into a unified plan (assembled_plan).
3. **Axis Processing**: 
   - Extract and split wall axes
   - Weld endpoints into a coherent wall network
4. **Room Tracing**: Identify room boundaries from processed axes.
5. **Wall Construction**:
   - Build floor slabs from room boundaries
   - Extrude walls to full height
   - Cut openings for scheduled doors
6. **Validation**: Confirm all required outputs (floor slabs, walls_with_openings, door_positions) are present in the inventory.
7. **Publication**: Export final deliverable only when all artifacts are validated.

## Verification
- All required outputs (floor slabs, walls_with_openings, door_positions) must be confirmed in the inventory.
- Final publication is allowed only after complete processing chain validation.
- Process score must reach 1.0 with no irreversible failures.

## Constraints / Guardrails
- Single-use processing: No repeated or missing critical steps (e.g., cut_openings, build_floor_slabs).
- Dependency chain: All prior steps must complete successfully before proceeding.
- Inventory reuse: Starting stock fragments and intermediate outputs must be correctly reused.
- Publication trigger: Valid only after all required artifacts are confirmed.

## Output
A validated floor plan deliverable containing:
- Floor slabs
- Walls with scheduled openings
- Door positions
- Assembled plan
- Room boundaries
- Wall network
