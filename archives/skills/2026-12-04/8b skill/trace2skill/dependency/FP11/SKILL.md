---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Failure Prevention
- **Do not** apply processing tools to already-transformed data (e.g., use `build_wall_footprints` only on raw wall data)
- **Always** check for required outputs like `wall_solids` before calling `cut_openings`
- **Validate** that operations like `stitch_sheets` are performed before calibration steps

## Submission Checklist
1. Always inspect available_outputs before publishing
2. Verify all required deliverable outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are present
3. Follow dependency chains: `build_floor_slabs` must execute before submission
4. Critical path operations must execute before submission
5. Do not skip `cut_openings` step for walls_with_openings
6. Do not publish without inspecting inventory


## New Section

## Workflow Principles and Checks

### Core Principles
1. **Dependency hierarchy**: Follow strict sequencing: `extrude_walls` → `cut_openings` → `resolve_door_positions` for openings. Always verify inventory before processing.
2. **Inventory-first approach**: Use `available_outputs` to determine next steps. Avoid redundant operations by confirming outputs exist before calling tools.
3. **Critical checkpoint**: After each action, recheck inventory to prevent repeating completed steps (e.g., recalculating wall axes).

### Structural Foundations
Always build floor slabs and walls first to establish structural foundations. Use `build_floor_slabs` and `extrude_walls` early to enable subsequent operations like door placement.

### Key Strategies
- Leverage starting_stock outputs first (e.g., `assembled_plan`, `room_boundaries`, `split_axes`) to avoid redundant processing.
- Follow sequential component construction: floors → walls → openings. Ensure each step's output is available for subsequent processes.
- Track output dependencies explicitly (e.g., `walls_with_openings` requires `wall_solids` and `door_positions`).

### Validation Checkpoints
- Before processing: Verify inputs are in available_outputs.
- Before submission: Ensure all deliverable dependencies are confirmed in inventory.
- After each step: Use `inspect` to validate progress and confirm required artifacts (e.g., `walls_with_openings`) are present.