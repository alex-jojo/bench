# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
For detailed workflow patterns, see: [Workflow Patterns](references/workflow-patterns.md) (use when resolving complex dependencies).


## Inventory Reuse and Inspection
1. Use `inspect` first to identify available_outputs in starting_stock.
2. Reuse existing inventory items (e.g., `assembled_plan`, `wall_network`) to avoid redundant processing.
3. Validate inventory completeness with `inspect` before calling `publish`.


## Structural Processing Dependency Sequence
Follow this sequence: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `resolve_door_positions` to build stable structural context before positional data resolution.


## Prioritize Calibration for Coordinate Consistency
Always execute `calibrate_mosaic` on the assembled_plan before structural analysis to ensure spatial alignment across dependent operations.


## Validation Checkpoints

1. **Inventory Audit**: Use `inspect` to cross-reference starting_stock with required deliverables
2. **Dependency Map**: Create mental model of tool prerequisites (e.g., `cut_openings` requires `door_positions`)
3. **Submission Readiness**: Only call `publish` when all artifacts are confirmed in inventory


## Workflow Example: Wall Openings

For deliverables requiring `walls_with_openings`:
1. Verify `wall_footprints` exists in starting_stock
2. Run `extrude_walls` → `resolve_door_positions` → `cut_openings`
3. Confirm `walls_with_openings` in available_outputs
4. Call `publish` only after all prerequisites are confirmed


## Core Principles

- **Reuse existing inventory**: Verify starting_stock for pre-existing artifacts before initiating new processing. Skip operations whose outputs are already present in the confirmed inventory.
- **Chain dependencies explicitly**: Execute operations in an order that guarantees input availability for downstream tools. Example sequences:
  - `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (for wall openings)
  - `weld_endpoints` → `split_axes` → `trace_rooms` (for room boundary detection)
- **Prioritize deliverable requirements**: Skip non-essential operations (e.g., `calibrate_east_sheet`, `trace_rooms`) unless directly required for the target output.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of successful processing sequences and verification checks.
---

# Workflow Patterns Reference

## Foundational Geometry Sequence
1. `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `extrude_walls`
   *Creates a robust wall network for downstream operations*

## Output Reuse Checklist
- Always check `starting_stock` for pre-assembled items (e.g., `assembled_plan`, `metric_mosaic`)
- Avoid reprocessing items already in confirmed inventory

## Pre-Submission Verification
1. Use `inspect` to list available_outputs and remaining resources
2. Confirm all required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are in confirmed inventory
3. Only then call `publish` to finalize the work order

