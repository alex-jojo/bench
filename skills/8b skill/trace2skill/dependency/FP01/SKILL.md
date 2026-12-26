---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Processing Sequence
1. Calibrate fragments (east/west) → Stitch sheets → Extract axes → Split intersections → Weld endpoints → Extrude walls → Resolve door positions → Cut openings
2. Build floor slabs when 'floor_slabs' is in required_output
3. Always verify 'walls_with_openings', 'floor_slabs', 'assembled_plan', and 'metric_mosaic' exist in available_outputs

## Pre-Submission Verification
- Confirm all required outputs (floor_slabs, wall_solids, walls_with_openings) are present
- Validate door/doorway positioning artifacts are complete
- Ensure no missing intermediate outputs from prior steps
- Use `inspect` to validate inventory before invoking `publish`

## Dependency Validation Checklist
- Cross-reference required outputs with available_outputs
- Execute missing processing steps in dependency order
- Use `inspect` after each critical operation
- Never call `publish` without complete deliverable artifacts

## Workflow Best Practices
- **Calibration Sequence**: Calibrate east/west fragments separately (`calibrate_east_sheet`, `calibrate_west_sheet`) before stitching (`stitch_sheets`). Process axes by splitting (`split_intersections`) then welding endpoints (`weld_endpoints`) to form continuous wall networks. Resolve door positions (`resolve_door_positions`) only after dependencies are resolved.
- **Prerequisite Validation**: Verify all input dependencies (e.g., `assembled_plan`, `wall_network`) are present via `inspect` before executing operations. Avoid redundant steps by reusing starting_stock artifacts.
- **Sequential Dependency Management**: Build foundational elements (walls, axes) first, then specialized features (openings, doors), followed by finishing touches (floors, boundaries).
- **Inventory Optimization**: Maintain 8 work units for submission by minimizing unnecessary steps. Confirm all required deliverables (e.g., `walls_with_openings`, `floor_slabs`, `room_boundaries`) are present before `publish`.
- **Resource Management**: Execute only operations strictly required for the final deliverable. For spatial operations (e.g., `extrude_walls`, `cut_openings`), ensure `assembled_plan` and `wall_network` are in inventory.
- **Structural Foundations**: Prioritize walls first to establish spatial relationships before adding openings or floors. Validate inventory completeness before submission.
