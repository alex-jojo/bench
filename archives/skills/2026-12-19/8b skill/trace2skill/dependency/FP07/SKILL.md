---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify critical outputs (e.g., floor_slabs, walls_with_openings, door_positions) exist in inventory before publishing. Complete processing in this sequence: build_floor_slabs → extrude_walls → resolve_door_positions → cut_openings. Use inspect after major steps to confirm availability; backtrack to complete missing prerequisites. Do not submit until all deliverable components are explicitly verified, including wall networks, split axes, and metric mosaics.

### Key Workflow Principles
- **Reuse preexisting outputs**: Check `available_outputs` first and reuse artifacts like `assembled_plan` and `split_axes` to minimize processing steps.
- **Prioritize critical dependencies**: Ensure prerequisites like `room_boundaries` are completed before dependent steps like `build_floor_slabs`.


## New Section

## Validation Checkpoints
1. Confirm all required outputs are in inventory before submission
2. Verify wall solids and openings are created before final assembly
3. Check for missing dependencies like `wall_axes` or `door_positions`

## Dependency Verification Checklist
- Check for required outputs in inventory before proceeding
- Validate implicit dependencies between operations
- Confirm all mandatory deliverable components exist before publishing

### Critical Validation Steps
Before using `publish`, cross-check available_outputs against the deliverable's requirements. Required outputs include: floor_slabs, wall_solids, walls_with_openings, door_positions, and room_boundaries. Use `inspect` to confirm these are present.

## Mandatory Processing Sequence
Follow this order: 1. Build floor slabs 2. Extrude walls 3. Cut openings 4. Resolve door positions 5. Inspect inventory. Skipping steps creates incomplete artifacts.

## Do Not Submit Without
All structural components (floors, walls, openings) and spatial definitions (rooms, axes) must be present. Use `inspect` periodically to track progress.
## Critical Workflow Steps

### Establish Foundation Before Detailing
Trace rooms first to define spatial relationships, ensuring alignment for subsequent operations like floor slabs and walls.

### Leverage Pre-Calibrated Fragments
Check for existing calibrated sheets (`east_metric`, `west_metric`) and use the assembled plan to avoid redundant calibration steps.

### Sequence Precision Operations First
Resolve door positions before cutting openings to ensure accurate placement in wall solids.

## Workflow Steps
Follow this dependent output chain: axes → network → footprints → rooms → slabs. Ensure each operation has required inputs available before execution.

## Validation Check
Always verify inventory completeness before submission. Confirm all required outputs (e.g., floor_slabs) are explicitly generated.

## Topological Preparation
Split axes and weld endpoints to create a coherent wall network before geometry generation. This resolves spatial relationships critical for accurate room tracing.

## Critical Operation Dependencies
Always verify foundational operations (e.g., wall networks, room boundaries) are complete before executing dependent tasks like `resolve_door_positions`. Critical operations require their prerequisites to be in the inventory.

## Final Submission Validation
Before using the submission tool, confirm all required outputs (e.g., `door_positions`) are present in the inventory. This prevents submission errors and ensures deliverable completeness.
