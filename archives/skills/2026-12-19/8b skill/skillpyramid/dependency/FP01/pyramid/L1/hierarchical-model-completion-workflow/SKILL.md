---
name: hierarchical-model-completion-workflow
description: |
  A layered workflow for completing architectural models through sequential calibration, wall processing, structural definition, floor slab generation, and final publication.
---

## Purpose
Provides a structured sequence for assembling and finalizing architectural models by integrating calibration, wall network creation, structural elements, and floor slabs.

## When to Use
When assembling a complete architectural model from fragmented drawings, requiring calibration, wall processing, structural definition, and floor slab generation.

## Inputs / Expected Context
Calibrated fragments (`east_metric`, `west_metric`), assembled plan (`assembled_plan`), wall axes, intersections, and network.

## Workflow
1. **Calibration**: Align fragments using `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` to create an assembled plan.
2. **Wall Processing**: Extract and refine wall axes with `extract_wall_axes`, split intersections via `split_intersections`, and weld endpoints to form a wall network.
3. **Structural Definition**: Extrude walls into solids using `extrude_walls`, resolve door positions with `resolve_door_positions`, and cut openings to generate `walls_with_openings`.
4. **Floor Slabs**: Trace rooms with `trace_rooms` to define boundaries, then build floor slabs using `build_floor_slabs`.
5. **Publication**: Finalize the model with `publish` after all structural and spatial elements are resolved.

## Verification
Confirm all intermediate outputs (`assembled_plan`, `wall_network`, `walls_with_openings`, `room_boundaries`, `floor_slabs`) are present before publication.

## Constraints / Guardrails
- Steps must be executed in sequence; skipping any phase invalidates the workflow.
- All required outputs for subsequent steps must be available; no tool repetition allowed.
- Calibration and assembly are prerequisites for all subsequent operations.

## Output
A complete architectural model with calibrated fragments, structured walls, resolved openings, traced rooms, and generated floor slabs, ready for publication.
