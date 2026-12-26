# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Structural Processing Order
- **Structural First**: Build walls (`extrude_walls`) before openings (`cut_openings`) and floors (`build_floor_slabs`).
- **Dependency Chains**: Follow `walls_with_openings` → `room_boundaries` → `floor_slabs` sequence.
- **Verification**: Use `inspect` to confirm all required artifacts are present before publishing.


## Learning objective

## Best Practices

### Dependency Management
Always check for pre-assembled components (e.g., `assembled_plan`, `metric_mosaic`) before calibrating. Process spatial dependencies topologically: `weld_endpoints` → `extract_wall_axes` → `split_intersections` → `wall_network` → `resolve_door_positions`. Reuse starting stock artifacts like `wall_network` and `door_positions` to avoid redundant processing.

### Workflow Principles
1. **Assess initial stock first**: Reuse existing outputs like `wall_network` and `door_positions` from starting_stock.
2. **Sequential Dependency Check**: Verify each processing step's output is available before proceeding (e.g., `weld_endpoints` → `extract_wall_axes` → `extrude_walls` → `cut_openings` → `build_floor_slabs`).
3. **Inventory-Driven Actions**: Use `available_outputs` to determine next operations.
4. **Final Validation**: Confirm all required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) exist before submission.

### Critical Processing Chains
- **Wall Construction**: `build_wall_footprints` → `extrude_walls` → `cut_openings` → `walls_with_openings`
- **Floor Slabs**: Always call `build_floor_slabs` before publication. Verify `floor_slabs` exists via `inspect`.
- **Door Positioning**: `resolve_door_positions` must precede `cut_openings` and `publish`

### Submission Checklist
- Confirm `floor_slabs`, `walls_with_openings`, and `room_boundaries` are available
- Validate all required outputs (e.g., `door_positions`, `wall_solids`) are present
- Ensure no redundant processing of existing outputs
- Final inventory verification before using `publish`

- [workflow-patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Wall Construction Workflow
1. Use `build_wall_footprints` to establish base wall structure
2. Run `extrude_walls` to create full-height wall solids
3. Apply `cut_openings` with door positions to create openings
4. Verify `walls_with_openings` exists before proceeding

### Submission Checklist
- Confirm all required artifacts are in `available_outputs`
- Ensure no processing steps were skipped in critical chains
- Validate outputs match deliverable specifications

### Floor Slab Workflow
- Always call `build_floor_slabs` before publication
- Use `inspect` to verify `floor_slabs` exists in inventory

