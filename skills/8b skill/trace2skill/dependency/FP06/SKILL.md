---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Critical Workflow Steps
1. **Verify initial inventory** contains `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_network`, `door_positions`, and `source_sheets`
2. **Execute sequential processing**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `walls_with_openings` → `trace_rooms` → `build_floor_slabs`
3. **Validate dependencies**: `wall_network` precedes `wall_footprints`, `door_positions` precedes `walls_with_openings`, and `room_boundaries` precedes `floor_slabs`
4. **Use exactly 7 work units** (12 → 5) and 8 calls (14 → 6). Consume 1 work unit per processing step, 0 for publish. Never repeat operations or skip steps

## Dependency Inference
- Analyze starting_stock and target output to identify required processing steps
- Verify dependencies using learned sequences from successful trajectories
- Confirm inventory completeness before using publish tool

## Submission Validation
- Only publish when `floor_slabs` appears in available_outputs
- Always inspect inventory at critical decision points
- Cross-check tool outputs with task requirements - `build_floor_slabs` is mandatory for floor slabs

**Warning**: Skipping steps or invalidating dependencies voids the candidate
