---
name: sequence-based-floor-plan-assembly
description: |
  A high-level abstract skill defining the procedural schema for assembling floor-plan models through sequential tool application.
---

# Sequence-Based Floor-Plan Assembly

## Purpose
Provide a structured workflow for assembling floor-plan models by sequentially applying wall preparation, room/door processing, and structural completion operations.

## When to Use
Tasks requiring sequential tool application to assemble floor-plan models with defined spatial relationships and structural components.

## Inputs / Expected Context
- Starting stock containing base plan fragments (e.g., assembled_plan, source_sheets)
- Intermediate outputs from prior processing steps (e.g., wall_axes, wall_network)
- Required deliverables (e.g., floor_slabs, walls_with_openings)

## Workflow
1. **Wall Preparation**: 
   - Extract wall axes and split intersections
   - Weld endpoints to form coherent wall network
   - Build wall footprints and trace room boundaries

2. **Room/Door Processing**: 
   - Resolve door positions using wall axes and network
   - Cut scheduled openings in wall solids

3. **Structural Completion**: 
   - Extrude walls to full height
   - Build floor slabs
   - Stitch fragments into assembled plan

4. **Publication**: 
   - Confirm all required artifacts (e.g., door_positions, walls_with_openings) are in confirmed inventory
   - Execute publish when deliverable (e.g., complete_model) is fully realized

## Verification
- All required outputs (e.g., door_positions, walls_with_openings) are confirmed in available_outputs
- Sequential processing steps are completed without irreversible failures
- Final deliverable (e.g., complete_model) is present in inventory

## Constraints / Guardrails
- Operations must follow strict sequential order (wall prep → room processing → structural completion)
- Single-use processing: Cannot repeat completed operations
- Calibration tools (e.g., calibrate_east_sheet) are optional if starting stock contains assembled_plan
- Missing intermediate outputs void the candidate and end the order

## Output
A completed floor-plan model with spatially coherent walls, rooms, and structural components, validated through sequential processing and final publication.
