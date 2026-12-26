---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Key Workflow Principles

- **Leverage Starting Stock**: Always check `starting_stock` first to reuse pre-existing outputs like `assembled_plan`, `wall_network`, and `metric_mosaic`.
- **Process in Structural Order**: Follow foundational steps first (e.g., footprints → solids → openings) before addressing floors or final outputs.
- **Verify Inventory**: Use `inspect` to confirm all required artifacts (e.g., `walls_with_openings`, `room_boundaries`) are present before calling `publish`.

### Core Dependency Workflow
Establish foundational elements first: build wall footprints → extrude walls → resolve door positions → cut openings. This sequence ensures subsequent operations have valid inputs and avoids rework.

### Output Validation Checklist
Before initiating any process, verify required outputs exist in the confirmed inventory. Use `inspect` to confirm availability of prerequisites like `wall_solids` or `door_positions`.

### Critical Processing Sequence
1. Trace rooms → extract wall axes → split intersections → weld endpoints → build wall network
2. Extrude walls → resolve door positions → cut openings → build floor slabs
3. Validate all deliverable components (e.g., `walls_with_openings`) match requirements before using `publish`.


## New Section

## Dependency Resolution Strategy
1. Check available_outputs for required inputs before each processing step
2. Process in dependency order: extract axes → split intersections → weld endpoints → build wall network
3. Validate inventory state with `inspect` after critical operations like `stitch_sheets` and `calibrate_mosaic`