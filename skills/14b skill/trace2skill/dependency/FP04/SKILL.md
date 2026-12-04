---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## New Section

## Workflow Principles

Follow these core strategies derived from successful execution patterns:

### Sequential Structural Assembly
Prioritize foundational elements (wall footprints, wall networks) before specialized components (floors, openings). Mirror construction workflows by completing structural frameworks before adding finishing touches.

### Inventory-Driven Workflow
Verify required outputs are present in inventory before submission. Use the `inspect` tool to confirm all prerequisites for `publish` are met, avoiding premature submission.

### Leverage Existing Networks
Check starting_stock for precomputed structural relationships (e.g., wall_network). Reuse these elements when possible to avoid redundant processing and improve efficiency.

## New Section

## Geometric Dependencies

Sequence operations to maintain spatial integrity:
1. **Extrude walls** (`extrude_walls`) to create `wall_solids`
2. **Resolve door positions** (`resolve_door_positions`) using `wall_solids`
3. **Cut openings** (`cut_openings`) in `wall_solids`

> Example: Always run `resolve_door_positions` before `cut_openings` to ensure accurate spatial alignment.

## New Section

## Submission Verification

Before using `publish`, confirm all required deliverable components exist in available_outputs. For a complete_model, verify `floor_slabs` and `walls_with_openings` are both present. Use `inspect` to validate inventory status if uncertain.

> Tip: Avoid redundant calls by skipping tools like `build_floor_slabs` or `trace_rooms` if unrelated to the target output.

## New Section

## Dependency Mapping

Map required outputs to their producing tools explicitly:
- `door_positions` → `resolve_door_positions`
- `floor_slabs` → `build_floor_slabs`
- `walls_with_openings` → `cut_openings` (requires `wall_solids` + `door_positions`)
- `assembled_plan` → `stitch_sheets`
- `metric_mosaic` → `calibrate_mosaic`
- `wall_solids` → `extrude_walls` (required before `cut_openings`)

Always verify deliverables are explicitly produced by their target tool.

## New Section

## Backward-Chaining Strategy

Start with the target deliverable and identify prerequisites by working backward through the processing graph. For example, to resolve door positions (`door_positions`), first ensure `wall_network` and `room_boundaries` are completed. Align processing steps with final output requirements to skip non-essential operations.

## New Section

## Inventory Reuse Rules

Always check `starting_stock` and `available_outputs` first. Reuse confirmed outputs like `assembled_plan`, `wall_network`, and `room_boundaries` before initiating new processing. Avoid reprocessing operations listed in `episode_completed_operations`.