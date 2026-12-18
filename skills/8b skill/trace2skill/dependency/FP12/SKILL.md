# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect inventory with `inspect` before `publish`. Critical wall processing requires: `extrude_walls` → `resolve_door_positions` → `cut_openings`. Verify prerequisites like `wall_solids` before irreversible steps. Trace dependency chains to ensure outputs like `door_positions` are generated via `resolve_door_positions`.

See [workflow-patterns.md](references/workflow-patterns.md) for detailed dependency sequences when handling wall assemblies.

## Core Workflow Principles
- **Dependency ordering**: Execute in logical sequences (e.g., calibrate fragments → assemble plan → resolve door positions → extrude walls → cut openings). Critical path examples: build wall_axes → split_axes → wall_network before deriving room_boundaries or floor_slabs.
- **Artifact reuse**: Leverage starting_stock and available_outputs first. Use pre-existing outputs like assembled_plan, metric_mosaic, wall_network, and room_boundaries to avoid redundant processing.
- **Completeness checks**: Verify all required deliverables (e.g., walls_with_openings, floor_slabs) exist in inventory before publishing. Never proceed without validating prerequisites like wall_axes, door_positions, or metric_mosaic.

## Validation Checkpoints
1. **Inventory verification**: Run `inspect` after every tool use to confirm new outputs are in the inventory. Always check for required artifacts (e.g., door_positions, walls_with_openings) before critical operations.
2. **Failure prevention**: Repeating completed operations or proceeding with missing inputs voids the solution. Follow structural order: extrude walls before openings (wall_solids → walls_with_openings), trace rooms first to establish spatial boundaries, and build foundational elements (floor slabs, walls) before adding modifications.
3. **Submission readiness**: Confirm all deliverables (e.g., floor_slabs, walls_with_openings) are in inventory before using `publish`. Validate metric_mosaic calibration and door_positions alignment with wall_network.

## Foundational Processing Steps
1. **Prioritize structural foundations**: Build wall footprints → extrude walls → cut openings. Resolve door positions only after walls_with_openings exists.
2. **Reuse preexisting artifacts**: Leverage starting_stock and intermediate outputs (e.g., use assembled_plan for calibrating fragments, reuse wall_network for tracing rooms).

## Pre-Submission Checklist
- Validate all required outputs (floor_slabs, room_boundaries, etc.) are in inventory
- Confirm no missing processing steps
- Use inspect tool to verify completeness before publish


## File references/workflow-patterns.md

## Wall Assembly Workflow
1. Start with `extrude_walls` to create wall_solids
2. Use `resolve_door_positions` to determine openings
3. Apply `cut_openings` to produce walls_with_openings
4. Always verify available_outputs before tool execution

Common failure pattern: Attempting to use `build_wall_footprints` without first creating wall_solids

