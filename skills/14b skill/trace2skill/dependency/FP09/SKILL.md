# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
For detailed geometric processing patterns, see: [Geometric Processing Patterns](references/geometry-workflow.md). For common processing sequences, see: [Dependency Patterns](references/dependency-patterns.md).


## Pre-Submission Validation Checkpoints
Before `publish`, verify:
- All required deliverables (e.g., `floor_slabs`, `walls_with_openings`, `metric_mosaic`) are in available_outputs
- Use `inspect` to cross-check `episode_completed_operations` against required deliverables
- Confirm `walls_with_openings` is produced after `cut_openings` completes
- Ensure door positions are resolved after wall_network formation


## Structural Processing Sequence
Follow this processing order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`. This ensures foundational elements are complete before adding details and maintains geometric consistency.


## Critical Dependency Rules
1. Always validate tool prerequisites using `inspect` before execution
2. Prioritize the minimal path to the target output (e.g., `extrude_walls` → `cut_openings` for `walls_with_openings`)
3. Avoid unrelated operations that do not contribute to the final deliverable
4. Use `inspect` to confirm inventory state before irreversible operations

### Dependency Validation Checklist
- [ ] Confirm input requirements for each tool
- [ ] Verify prerequisite outputs exist in inventory
- [ ] Ensure operation sequence aligns with target deliverable
- [ ] Use `inspect` to audit inventory before irreversible actions


## Processing Dependency Rules

1. **Map deliverables to toolchains**: For "room floors and walls with door openings", execute: `build_floor_slabs` + (`build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings`)
2. **Verify inventory completeness**: Use `inspect` tool before `publish` to confirm all required artifacts (e.g., `floor_slabs`, `walls_with_openings`) exist in inventory
3. **Submission protocol**: Only invoke `publish` when all target components are confirmed in inventory via `inspect`


## Geometric & Structural Processing Sequences
Follow these ordered workflows:
1. **Geometric Processing**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` (creates wall_network for door positioning)
2. **Structural Assembly**: `build_floor_slabs` → `build_wall_footprints` → `extrude_walls` → `cut_openings` (maintains dependency order to prevent conflicts)


## Inventory Inspection First
Always use the `inspect` tool first to identify available_outputs and episode_completed_operations. Prioritize reusing existing artifacts before initiating new processing steps. Check starting_stock for pre-existing components like assembled_plan, split_axes, or wall_axes to avoid redundant processing.


## File references/dependency-patterns.md

---
name: dependency-patterns
description: Common processing sequences for critical deliverables
---

# Processing Dependency Patterns

## Minimal Path Examples

### For `walls_with_openings`:
1. `extrude_walls` → produces `wall_solids`
2. `cut_openings` → requires `wall_solids` → produces `walls_with_openings`

### For `metric_mosaic`:
1. `stitch_sheets` → produces `assembled_plan`
2. `calibrate_mosaic` → requires `assembled_plan` → produces `metric_mosaic`

## Red Flags
- ❌ `build_wall_footprints` without `walls_with_openings` target
- ❌ `cut_openings` without prior `extrude_walls`
- ❌ Submitting before `inspect` confirms inventory completeness

## File references/geometry-workflow.md

---
name: geometry-workflow
description: Detailed workflow for spatial data processing
---

# Geometric Processing Patterns

## Core Sequence
1. **Extract Wall Axes** (`extract_wall_axes`): Identify base wall lines across the plan
2. **Split Intersections** (`split_intersections`): Break axes at crossings/junctions
3. **Weld Endpoints** (`weld_endpoints`): Join coincident endpoints into continuous walls

## Why This Order Matters
- Creates topological continuity for accurate door positioning
- Ensures stable geometry for wall extrusion and opening cuts
- Prevents fragmented wall networks that cause processing failures

## Edge Case Handling
- If `split_axes` exists in inventory, skip `extract_wall_axes`
- Always validate `wall_network` output before proceeding to `extrude_walls`

