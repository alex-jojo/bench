---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Verify required output existence: Check the task's 'required_output' field to ensure all deliverables are explicitly defined.
2. Follow assembly workflow: Use stitch_sheets and calibrate_mosaic to combine components into the final model.
3. Avoid premature submission: Always inspect available_outputs after each step before publishing.
4. Confirm final deliverable: Ensure 'complete_model' is explicitly listed in available_outputs before attempting to publish.

## Validation Checklist
- **Always call required tools**: Explicitly use tools like `resolve_door_positions` for outputs like `door_positions`.
- **Pre-publish inventory check**: Use `inspect` to verify all required outputs are present before `publish`.
- **Tool documentation review**: Consult tool descriptions to confirm which tools produce specific outputs.

## Verification Steps
- Always call required tools (e.g., 'build_floor_slabs') in sequence
- Use 'inspect' to confirm outputs before publishing
- Verify all required artifacts (e.g., 'floor_slabs') exist in available_outputs

## Processing Order
Execute in this sequence: build_wall_footprints → extrude_walls → trace_rooms → resolve_door_positions → cut_openings. This ensures dependencies are resolved before critical steps.

## Artifact Production Sequence
Start with extrude_walls to generate wall_solids, then trace_rooms for room boundaries. Follow with build_floor_slabs for floors. Always reuse assembled_plan and metric_mosaic from starting_stock when available.

## Output Reuse
Prioritize reusing available_outputs like wall_solids, door_positions, and walls_with_openings to avoid redundant processing.

## Pre-Submission Verification
Before calling publish, confirm floor_slabs, walls_with_openings, room_boundaries, and all required artifacts are in the confirmed inventory. Use inspect as a checkpoint to verify inventory state.


## References

### workflow-checklist.md
- Contains detailed steps for verifying output availability
- Examples of valid workflow sequences
- Patterns to avoid voiding candidates

### workflow-patterns.md
- Detailed patterns for tool calling and validation
- Example workflow: `inspect()`, `resolve_door_positions()`, `inspect()`, `publish()`