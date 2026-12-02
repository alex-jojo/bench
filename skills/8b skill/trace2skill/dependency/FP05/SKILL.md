# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always inspect available_outputs before publishing. Verify all required deliverables (e.g., `floor_slabs`, `walls_with_openings`) are present through complete processing chains. Follow sequential processing: `build_floor_slabs` → `extrude_walls` → `cut_openings` → `weld_endpoints` → `publish`. For walls, execute `wall_axes` → `split_axes` → `weld_endpoints` → `extrude_walls` → `cut_openings` in order. Validate dependencies: use `inspect` to confirm outputs like `door_positions` are paired with `walls_with_openings`.

### Key Workflow Principles
- **Calibrate Fragments First**: Calibrate east/west fragments before stitching
- **Structural Processing Order**: `extract_wall_axes` → `split_intersections` → `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **Track Inventory with Inspection**: Use `inspect` after each step to verify available outputs
- **Process in Dependency Order**: Ensure prerequisites exist before dependent operations (e.g., `wall_solids` before `cut_openings`)
- **Leverage Starting Stock**: Reuse pre-existing outputs like `assembled_plan` and `wall_network`


## Key Strategies

- **Reuse starting stock**: Use `assembled_plan`, `wall_network`, and `split_axes` as base inputs
- **Structural processing**: Follow wall hierarchy (footprints → solids → openings) before room identification
- **Final validation**: Confirm `walls_with_openings` and `floor_slabs` exist before submission
- **Critical path verification**: Validate complete output chains before submission
- **Dependency tracing**: For missing outputs, identify required tools via output dependencies and execute in correct order

- [Workflow Patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Dependency Resolution Patterns

### Critical Path Verification
- Always validate complete output chains before submission
- Use `inspect` after every major processing step
- For missing outputs:
  1. Check if output is in starting_stock
  2. Identify required tools via output dependencies
  3. Execute missing tools in correct order

### Common Failure Prevention
- Never call `publish` with incomplete inventory
- Verify all required outputs match deliverable requirements
- Re-inspect after each tool execution

## Door Positioning Workflow
1. Ensure `resolve_door_positions` executed before submission
2. Avoid non-essential tools like `split_intersections`
3. Cross-check available_outputs with deliverable requirements

## Structural Element Sequence
Process walls in this order: `extract_wall_axes` → `split_intersections` → `extrude_walls` → `resolve_door_positions` → `cut_openings`

## Verification Checklist
- Confirm all required outputs (e.g., `walls_with_openings`, `floor_slabs`) in inventory
- Ensure no missing intermediate steps
- Validate metric consistency across fragments

