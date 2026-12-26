# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect inventory with `inspect` before publishing. Verify required outputs like 'walls_with_openings', 'floor_slabs', and 'door_positions' are present. Follow processing sequences: trace_rooms → extract_wall_axes → extrude_walls → cut_openings. Critical dependencies like wall_solids must be generated before modifying wall structures. Focus exclusively on processing steps that generate required deliverable outputs (e.g., resolve_door_positions for door positions). Avoid unrelated operations like split_intersections or weld_endpoints when targeting specific artifacts.

### Key Workflow Principles
- Inspect starting_stock to avoid redundant processing
- Prioritize foundational tools: build wall footprints → extrude walls → cut openings
- Reuse artifacts: leverage assembled_plan/metric_mosaic from starting stock
- Structural first: complete floor_slabs/wall_solids before detail operations
- Verify completeness: inspect inventory before critical operations like publish

### Best Practices
- Trace rooms first for spatial alignment
- Reuse door_positions to avoid recalculating coordinates
- Sequential dependencies: walls exist before openings, verify all outputs before submission

### Critical Checkpoints
1. Confirm wall_axes/split_axes exist before wall_network
2. Ensure door_positions is available before cut_openings
3. Validate all required outputs (walls_with_openings, floor_slabs) in inventory


## Structural Processing Chain

1. Use `extrude_walls` to create wall_solids
2. Execute `resolve_door_positions` for door placements
3. Apply `cut_openings` to generate walls_with_openings
4. Confirm `walls_with_openings` exists before final submission

## Key Warning
Missing 'cut_openings' after 'resolve_door_positions' causes incomplete walls. Always inspect inventory before publishing.

## Processing Order

1. Create foundational elements (e.g., `wall_footprints`, `room_boundaries`).
2. Build structural components (e.g., `wall_solids`, `floor_slabs`).
3. Refine with openings and connections (e.g., `cut_openings`, `weld_endpoints`).
Ensure each step's outputs are available before proceeding.

## Inventory Verification

Before calling `publish`, use `inspect` to confirm all required outputs (e.g., `walls_with_openings`, `metric_mosaic`) are present. Validate that no missing dependencies exist in the confirmed inventory to prevent submission errors.

## Pre-Submission Validation

Always inspect inventory using `inspect` to confirm all required deliverable components are present before invoking `publish`. This prevents submission failures and ensures specifications are met.

- [verification-checks](references/verification-checks.md)

- [workflow-patterns](references/workflow-patterns.md)

## File references/verification-checks.md

---
# Verification Checklist

## Pre-Submission Requirements
- walls_with_openings must exist
- room_boundaries should be defined
- floor_slabs and wall_solids must be complete

## Validation Steps
1. Use inspect to confirm inventory
2. Verify no missing processing steps
3. Ensure final model meets target specifications
---

## File references/workflow-patterns.md

---
# Workflow Patterns

## Dependency Resolution
1. Use starting_stock as base inventory
2. Process foundational elements first (floors → walls → openings)
3. Always check for required inputs before operations

## Verification
- Confirm door_positions and walls_with_openings exist before submission
- Validate all required outputs are in inventory
- Use inspect tool to verify completeness

## Correct Processing Sequences
1. Use `extrude_walls` to create wall solids
2. Apply `cut_openings` to add scheduled openings
3. Confirm 'walls_with_openings' exists before publishing

## Wall Processing Pattern
1. Run `extrude_walls` to create wall_solids
2. Execute `resolve_door_positions` for door placements
3. Apply `cut_openings` to generate walls_with_openings

## Submission Checklist
- Verify all required artifacts match the deliverable's output list
- Confirm no processing steps are missing from the documented chain
---

