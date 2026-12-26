---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Key Workflow Principles
- **Foundational First**: Process floor slabs → walls → openings → rooms to satisfy dependencies
- **Leverage Starting Stock**: Prioritize pre-existing outputs like `assembled_plan`, `metric_mosaic`, and `wall_network` over reprocessing
- **Dependency Chaining**: Ensure outputs serve as inputs (e.g., `wall_axes` → `split_axes` → `wall_network`)

### Validation Checkpoints
1. Verify available_outputs contains required artifacts before processing
2. Confirm `inspect` shows complete inventory before `publish`
3. Validate critical dependencies (e.g., `walls_with_openings`, `floor_slabs`) are present
4. Check resource counts before extrusion/calibration operations

### Critical Execution Order
- Resolve door positions before cutting openings
- Complete wall networks before floor slab construction
- Always sequence operations to satisfy prerequisites for `cut_openings` and `publish`


## New Section

## Dependency Verification Checklist
1. Confirm `wall_solids` exists before `cut_openings`
2. Ensure `door_positions` is ready for opening placement
3. Use `inspect` to validate all required outputs
4. Never submit without `walls_with_openings`