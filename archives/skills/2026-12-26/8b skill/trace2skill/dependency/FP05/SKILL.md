---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify all required outputs specified in the task's `required_output` field are present before using `publish`. Trace dependency chains for composite deliverables like `complete_model` to ensure all sub-components (e.g., `floor_slabs`, `metric_mosaic`) are generated. Always follow this sequence for wall-related outputs: extract_wall_axes → extrude_walls → cut_openings → walls_with_openings. Use inspect tool before publish to confirm 'walls_with_openings' is in available_outputs. Avoid processing steps that produce outputs unrelated to the target deliverable. Complete critical processing sequences: trace_rooms → extrude_walls → cut_openings → build_floor_slabs. Never skip steps that produce prerequisite outputs like wall_solids or door_positions.


## Learning objective

## Required Construction Sequence
1. Build wall footprints
2. Extrude walls to create solids
3. Resolve door positions
4. Cut openings in wall solids
5. Verify walls_with_openings exists before publishing
## Critical Workflow Requirements
1. **Dependency Verification**: Confirm all required outputs (e.g., wall_solids, floor_slabs) exist in inventory before executing critical operations like cut_openings or publish.
2. **Sequence Enforcement**: Follow mandatory processing order: build_floor_slabs → extrude_walls → cut_openings → resolve_door_positions. Skip non-essential steps like split_intersections/weld_endpoints unless explicitly needed.
3. **Submission Validation**: Use inspect to verify complete inventory matches deliverable requirements. Only publish when all dependencies (walls_with_openings, door_positions) are confirmed.
4. **Redundancy Avoidance**: Prevent wasted work units by avoiding unnecessary tools. Cross-check available_outputs against target requirements before finalizing.

### Key Strategies
- Reuse pre-existing outputs to avoid redundant processing
- Process in topological order: stitch_sheets → extract_axes → split_intersections → weld_endpoints → extrude_walls → build_floor_slabs
- Verify inventory availability before critical steps (e.g., resolve_door_positions only after complete wall_network)

### Critical Dependency Order
Execute operations in this sequence: extract_wall_axes → split_intersections → weld_endpoints → extrude_walls → build_wall_footprints. This ensures all required inputs are available for subsequent steps.

### Resource Reuse and Inventory Management
Leverage starting_stock outputs like assembled_plan. Generate only necessary artifacts (e.g., wall_axes, split_axes) to avoid redundant processing. Always inspect available_outputs before operations requiring specific artifacts like door_positions or metric_mosaic.

### Validation Checkpoints
Confirm all required deliverables (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present in inventory before submission. Resolve door positions before cutting openings to prevent rework and ensure accurate positioning.
