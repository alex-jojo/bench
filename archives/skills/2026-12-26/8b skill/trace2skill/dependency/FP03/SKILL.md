---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Core Workflow Principles
- **Dependency sequencing**: Always execute foundational operations (e.g., `extract_wall_axes` → `weld_endpoints` → `split_intersections`) before specialized tasks.
- **Output reuse**: Check `available_outputs` before processing; avoid redundant operations like rebuilding `wall_solids`.
- **Target focus**: Directly invoke deliverable-specific tools (e.g., `resolve_door_positions`) after ensuring all prerequisites are in inventory.

## Avoid Common Pitfalls
- ❌ Do not skip foundational steps (e.g., `calibrate_mosaic` before `stitch_sheets`).
- ❌ Do not reprocess existing outputs (e.g., `extrude_walls` if `wall_solids` already exists).
- ❌ Do not attempt submission without confirming all deliverable requirements are met.

## Submission Validation Checklist
Use `publish` only when all required outputs (e.g., `walls_with_openings`) are confirmed in the inventory. Always verify input availability for critical operations like `cut_openings` by checking dependencies such as `wall_solids` and `door_positions` before execution.

## Artifact Reuse Policy
Reuse starting stock artifacts like `assembled_plan` and `wall_network` directly. Never reprocess outputs already in inventory.

## Required Output Verification
Always check `available_outputs` contains all required artifacts (e.g., `door_positions`, `walls_with_openings`) before using `publish`. Confirm prerequisite tools like `resolve_door_positions` execute before submission.

## Door Opening Workflow
When door openings are required:
1. Use `resolve_door_positions` to determine opening locations.
2. Apply `cut_openings` to wall solids to create openings.
3. Ensure `walls_with_openings` is present before proceeding to final steps.

## Sequential Dependency Management
Always process operations in strict output dependency order. Verify each step's output is available before proceeding to the next.

## Inventory Tracking with Inspection
Use the `inspect` tool implicitly by tracking `available_outputs` through each step. Confirm all required artifacts are present before initiating new processing.

## Validation Checkpoints

- Always verify `available_outputs` contains all required deliverables before submission
- Confirm `door_positions` is present before using `publish`
- Cross-check output dependencies against tool descriptions

## Processing Order

1. Create foundational outputs first (`wall_solids`, `wall_axes`)
2. Resolve dependencies sequentially
3. Validate outputs at each stage
4. Only submit when all required outputs are confirmed

> ⚠️ **Critical Workflow**: Always validate output dependencies explicitly. Repeated failures occur when processing steps are omitted or executed out of order. Follow the complete processing sequence: `build_floor_slabs` → `cut_openings` → `trace_rooms` → `split_intersections`. Missing artifacts cause submission rejection.


## Learning objective

## Critical Workflow Steps
1. Always extrude walls (`extrude_walls`) before cutting openings
2. Resolve door positions (`resolve_door_positions`) to determine openings
3. Cut openings into wall solids (`cut_openings`) using door positions
4. Verify `walls_with_openings` exists in inventory before submission

## Pre-Submission Checklist
- Use `inspect` to confirm all required outputs are present
- Ensure `walls_with_openings` is in inventory before calling `publish`
- Validate processing order follows prerequisite dependencies