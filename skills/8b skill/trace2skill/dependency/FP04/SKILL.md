---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Output Verification
Always confirm required outputs (e.g., 'floor_slabs', 'walls_with_openings') exist via `inspect` before submission. Trace dependencies explicitly: 'extrude_walls' must precede 'cut_openings', and 'resolve_door_positions' must complete before 'publish'.

### Submission Validation
Only call `publish` when the inventory contains all required artifacts. Cross-check available_outputs against the deliverable's requirements using `inspect`.

### Wall Preparation Sequence
Mandatory steps: 1. `extrude_walls` → 2. `resolve_door_positions` → 3. `cut_openings` to create walls_with_openings. Never skip prerequisite tools.

### Critical Workflow Patterns
1. **Sequential Wall Processing**: Extract wall axes, split intersections, then weld endpoints to form a coherent wall network. This ensures accurate room tracing and avoids fragmented data.
2. **Room Boundary Dependency**: Trace rooms before building floor slabs to align slabs with enclosed spaces, preventing misalignment errors.
3. **Target Focus**: Sequence operations directly contributing to the final deliverable (e.g., prioritize floor slabs over exploratory steps).

## Verification Checklist
1. Use `inspect` to validate output availability before processing
2. Cross-check required deliverables against the confirmed inventory
3. Only call `publish` when all components are present
4. Always check `available_outputs` before processing
5. Avoid operations that do not contribute to the final deliverable


## New Section

## Key Workflow Principles
- **Dependency Order**: Execute processing steps in dependency chains (e.g., calibration → axes → network) before resolving final outputs. Always resolve door positions before cutting openings. Process tasks in dependency order: trace rooms → resolve door positions → cut openings → weld endpoints. Extrude walls (`extrude_walls`) before creating floor slabs and cutting openings to maintain geometric dependencies.
- **Initial Stock First**: Prioritize reusing `assembled_plan`, `metric_mosaic`, and other starting_stock outputs.
- **No Redundancy**: Never reprocess completed operations; each tool is single-use.
- **Inventory Awareness**: Use `inspect` to verify available_outputs before each action, ensuring required inputs exist. Check starting_stock for pre-calibrated outputs like `assembled_plan` and `metric_mosaic` to avoid redundant processing.
- **Single-Use Planning**: Follow linear paths from initial stock to final output, avoiding redundant operations.