# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Validation Checkpoints
- After `weld_endpoints`, verify `wall_network` exists before proceeding to `trace_rooms`.
- Before `build_floor_slabs`, confirm `room_boundaries` are finalized.
- Use `inspect` to cross-check `episode_completed_operations` against required deliverables before submission.


## Operational Sequencing
Chain boundary-defining operations: Sequence operations to first define spatial boundaries (e.g., `extract_wall_axes` → `split_intersections` → `weld_endpoints`) before generating dependent outputs like `room_boundaries` or `floor_slabs`. Resolve positional data (e.g., `resolve_door_positions`) before modifying structural elements (e.g., `cut_openings`) to ensure accurate placement and avoid wasted work units.


## Inventory Management
Reuse completed outputs from starting_stock or confirmed inventory without reprocessing. Avoid redundant steps like recalibrating fragments or restitching sheets if `assembled_plan`, `east_metric`, and `west_metric` are already present. Check `starting_stock` and `available_outputs` before processing to prevent resource waste.


## Processing Order and Structural Foundations
Prioritize foundational operations before dependent tasks. Build wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) first to ensure structural data is available for downstream operations like resolving door positions (`resolve_door_positions`). Complete foundational elements (wall_network, room_boundaries) before adding details like floor_slabs and openings. Structural integrity must be established before detailing operations. Execute `build_floor_slabs` and `build_wall_footprints` first to establish stable geometry for subsequent operations.


## Required Deliverable Mapping
- "room floors" → `build_floor_slabs`
- "walls with door openings" → `cut_openings` after `extrude_walls`
- "complete_model" requires both `floor_slabs` and `walls_with_openings`

## Wall Processing Workflow
1. **Extrude Walls**: `extrude_walls` → wall_solids
2. **Resolve Openings**: `resolve_door_positions` → door_positions
3. **Cut Openings**: `cut_openings` → walls_with_openings

## Submission Validation Protocol
- Only call `publish` when all required outputs are confirmed in available_outputs via `inspect`
- Never assume outputs are present; explicitly verify using the inspect tool before final submission
- Repeated failed attempts to publish without verification will void the work order


## Critical Workflow Checks
1. Always cross-check generated outputs against explicit deliverable requirements
2. Use `inspect` to validate inventory completeness before submission
3. Refer to [deliverable mappings](references/deliverable-mappings.md) for required components

## Critical Processing Sequence
1. **stitch_sheets** → assemble_plan
2. **extract_wall_axes** → wall_axes
3. **resolve_door_positions** → door_positions
4. **publish** (only after all deliverable outputs are present)

DO NOT skip resolve_door_positions; it is required for door_positions which enables deliverable acceptance.


## Pre-Submission Verification

Before calling 'publish', confirm:
1. All required deliverables are explicitly listed in available_outputs
2. No critical processing steps are missing by cross-referencing tool-output dependencies
3. Use 'inspect' to audit inventory completeness if uncertain

- [processing-pipeline](references/processing-pipeline.md)

## File references/deliverable-mappings.md

---
name: deliverable-mappings
description: Mapping between deliverables and required processing steps
---

# Deliverable Production Requirements

- **room floors**: Requires `build_floor_slabs`
- **walls with door openings**: Requires `extrude_walls` → `cut_openings`
- **complete_model**: Requires both `floor_slabs` and `walls_with_openings`
- **metric_mosaic**: Requires `calibrate_east_sheet` → `calibrate_west_sheet` → `stitch_sheets` → `calibrate_mosaic`

## File references/processing-pipeline.md

---
name: processing-pipeline
description: Correct workflow for generating walls_with_openings
---

# Processing Pipeline for walls_with_openings

## Required Steps
1. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids` from `wall_footprints`
2. **Cut Openings**: Execute `cut_openings` on `wall_solids` to produce `walls_with_openings`
3. **Validation**: Use `inspect` to confirm `walls_with_openings` is in available_outputs before calling `publish`

## Common Mistakes
- Skipping `extrude_walls` or `cut_openings`
- Submitting before verifying output existence
- Performing unrelated operations like `build_floor_slabs`

