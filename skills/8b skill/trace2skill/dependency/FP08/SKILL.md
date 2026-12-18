---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Critical Validation Requirements
1. **Dependency Verification**: Confirm wall_solids, door_positions, and walls_with_openings exist in inventory before submission. Execute sequential processing: extrude_walls → cut_openings → resolve_door_positions for valid door opening data.
2. **Inventory Inspection**: Use 'inspect' tool after each critical step (wall_solids, walls_with_openings, room_boundaries) to validate outputs.
3. **Workflow Sequence**: Follow mandatory processing order: extract_wall_axes → split_intersections → resolve_door_positions → cut_openings. Validate all required artifacts match deliverable specifications before calling publish.



## Foundational Elements First

Begin with `extrude_walls`, `trace_rooms`, and `build_floor_slabs` to establish structural basis. These create prerequisites for subsequent operations, preventing dependency conflicts and ensuring model alignment.

## Sequential Processing

Follow this order: walls → rooms → floors → openings. Each step's output satisfies the next tool's requirements, maintaining continuous workflow.

## Completeness Verification

Before submission, confirm all required artifacts (`walls_with_openings`, `floor_slabs`, etc.) are in inventory. Use `inspect` to validate outputs and ensure no missing components before calling `publish`.



## Validation & Sequence Requirements
- Always inspect inventory using `inspect` before publishing
- Verify critical outputs (e.g., `floor_slabs`, `walls_with_openings`, `door_positions`) exist in available_outputs
- Follow mandatory sequences: `build_wall_footprints` → `extrude_walls` → `cut_openings` → `resolve_door_positions`
- Prioritize wall-related deliverables (footprints → solids → openings) over room tracing or calibration tools
- Implement checklist: 1) Confirm target output in inventory 2) Ensure full dependency resolution 3) Avoid premature submission


## Learning objective

## Inventory Management

Always check `available_outputs` before acting. Use it to:
1. Confirm required dependencies
2. Avoid repeating completed processing
3. Focus only on missing operations

This prevents resource waste and ensures correct sequencing.