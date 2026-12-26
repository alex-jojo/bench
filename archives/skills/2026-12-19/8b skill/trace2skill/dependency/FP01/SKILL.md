# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Infer reusable processing and acceptance rules from work-order histories. Follow the public task/tool interface while adhering to these patterns:

1. **Structural First**: Build wall networks (split_intersections → weld_endpoints) and extract axes before room detection or slab generation.
2. **Dependency Order**: Assemble_plan → extract_wall_axes → split_intersections → weld_endpoints → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings.
3. **Inventory Reuse**: Prioritize starting_stock outputs (e.g., east_metric/west_metric) and intermediate results to avoid redundant processing.
4. **Validation Check**: Confirm prerequisites before critical steps: wall_network (before extrusion), door_positions (before cut_openings), and metric_mosaic (before submission). Always verify dependencies by mapping deliverables to required tools (e.g., build_floor_slabs for floor_slabs). Use inspect after each major operation to track inventory changes and validate completeness. For complex dependencies, refer to [references/workflow-patterns.md](references/workflow-patterns.md) for validated sequences.


## New Section

## Critical Workflow Steps
1. Trace deliverable requirements to their prerequisite tools
2. Use `inspect` after each major operation to confirm outputs
3. Prioritize critical steps: extrude_walls before cut_openings
4. Validate inventory completeness with `inspect` before using `publish`
5. Never skip tools explicitly required for deliverables (e.g., resolve_door_positions)

## New Section

## Mandatory Workflow
1. Always extrude walls (`extrude_walls`) before cutting openings
2. Verify `wall_solids` and `walls_with_openings` exist via `inspect` before publishing
3. Confirm `floor_slabs`, `door_positions`, and all required artifacts are in inventory
4. **Critical warning**: Skipping wall extrusion or opening creation will cause publication failure

## File references/workflow-patterns.md

## Critical Dependency Sequence
1. Split axes at intersections (split_intersections)
2. Weld endpoints into a network (weld_endpoints)
3. Build wall footprints (build_wall_footprints)
4. Extrude walls into solids (extrude_walls)
5. Resolve door positions (resolve_door_positions)
6. Cut openings in walls (cut_openings)

This sequence ensures all prerequisites are met for subsequent operations.

