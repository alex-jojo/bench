# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Learning objective

### Core Dependency Workflow
1. Check starting_stock and target requirements before processing
2. Execute foundational operations first: build_wall_footprints → extrude_walls → weld_endpoints → trace_rooms → resolve_door_positions → cut_openings
3. Verify all outputs exist in available_outputs before using them as inputs
4. Use inspect tool after major operations to validate inventory state
5. Prioritize logical sequences: wall axes → network → solids → openings → door positions
6. Reuse available outputs (assembled_plan, metric_mosaic) to avoid recalibration
7. Validate inventory completeness before critical operations like cut_openings or publish

### Critical Dependency Checks
- Confirm wall_solids exist before cut_openings
- Ensure door_positions are generated before submission
- Always check available_outputs contains required artifacts (walls_with_openings, room_boundaries, floor_slabs)
- Never skip tools that produce required outputs
- Avoid unrelated operations (e.g., wall networks) when target-specific steps are pending

## Core Dependency Workflow

### Avoid Common Pitfalls
- Do not reprocess outputs already in starting_stock
- Do not submit until all deliverable dependencies are confirmed in inventory
- Always inspect inventory before critical operations to ensure required artifacts are available
- Follow sequential tool execution: build from foundational elements (e.g., wall footprints) to final deliverables
- Validate all prerequisites (e.g., wall_solids, door_positions) before executing critical operations like cut_openings

- [dependency-checks](references/dependency-checks.md)

## File references/dependency-checks.md

## Dependency Validation
1. Cross-reference deliverable requirements with available_outputs
2. If critical outputs are missing, execute their producing tools immediately
3. Never perform unrelated operations (e.g., wall networks) when target-specific steps (e.g., resolve_door_positions) are pending

### Example:
If door_positions is required:
1. Check if it's in available_outputs
2. If not, call resolve_door_positions before any other processing
3. Only proceed to submission when all required outputs are confirmed

