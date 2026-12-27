---
name: dependency-fp12-r09
description: |
  **Provisional Skill:** Manages structural integration workflows with critical validation steps for door placement and metric consistency.
---

# Structural Integration Workflow

## Purpose
Ensures sequential processing of structural elements with critical validation steps for door placement and metric consistency.

## When to Use
When sequential processing of wall axes, intersections, and room boundaries is valid, and final validation steps (e.g., door placement, metric consistency) are critical for acceptance.

## Inputs / Expected Context
- Wall axes (`wall_axes`)
- Split axes (`split_axes`)
- Wall network (`wall_network`)
- Room boundaries (`room_boundaries`)
- Metric mosaic (`metric_mosaic`)
- Assembled plan (`assembled_plan`)

## Workflow
1. Process wall axes, intersections, and room boundaries to establish structural framework.
2. [reuse skill: resolve-door-positions | when: wall_axes, split_axes, wall_network, room_boundaries, metric_mosaic available | provides: door_positions]
3. Validate door positions against wall solids and metric mosaic for coordinate alignment.
4. Publish final model only when all required outputs (door_positions, assembled_plan) are confirmed in inventory.

## Verification
- Confirm `door_positions` align with `wall_solids` and `metric_mosaic` in model coordinates.
- Ensure `assembled_plan` and `metric_mosaic` are consistent across fragments.

## Constraints / Guardrails
- Cannot proceed to publication without confirmed `door_positions`.
- Requires sequential processing of wall axes, intersections, and room boundaries.
- Metric consistency between fragments is non-negotiable.

## Output
Integrated structural model with validated door placements and metric consistency.
