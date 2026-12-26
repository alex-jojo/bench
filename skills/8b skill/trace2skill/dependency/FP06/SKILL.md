---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## New Section

## Key Strategies and Validation
- **Sequential Processing**: Complete intermediate outputs (wall_axes, split_axes) before dependent steps
- **Inventory-Driven Steps**: Act only on available_outputs; do not repeat prior operations
- **Calibration Checkpoints**: Calibrate east/west sheets and assembled plan before cutting operations or submission
- **Dependency Validation**: Confirm floor_slabs, walls_with_openings, and room_boundaries exist before submission
- **Artifact Reuse**: Leverage pre-existing artifacts like assembled_plan and door_positions to avoid redundant processing
## Validation Checkpoints
- Always verify required outputs (e.g., floor_slabs, walls_with_openings, door_positions) exist in available_outputs before publishing
- Follow sequential processing: extrude_walls → cut_openings, resolve_door_positions → cut_openings → publish
- Check required_output fields to prevent irreversible failures

## Core Workflow Principles
1. **Foundation First**: Build structural elements (walls, floors) before specialized features (openings, calibrations)
2. **Dependency Order**: Sequence operations by input-output relationships (e.g., extrude walls before cutting openings, build_wall_footprints → trace_rooms → build_floor_slabs)
3. **Inventory Validation**: Confirm all required outputs are present before submission

## Critical Warnings
- Do not repeat completed processing (e.g., re-executing extrude_walls after walls_with_openings exists)
- Always use inspect after every action to track inventory state

## Output Reuse
Prioritize existing artifacts from starting_stock like assembled_plan and metric_mosaic. Avoid redundant calibration steps by leveraging pre-existing components.
