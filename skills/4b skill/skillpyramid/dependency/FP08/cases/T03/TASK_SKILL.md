# Construct Floor-Plan Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Unify sequential wall and room processing to assemble a complete floor-plan model through structured architectural workflows. Specifically, generate floor slabs for every enclosed room using available structural and spatial data.

## Possible Strategies
1. **Confirm inventory**: Check if `floor_slabs` are already in the confirmed inventory. If present, skip further processing.
2. **Extract wall axes** (if not already confirmed) to establish spatial framework.
3. **Split intersections** (if not already confirmed) to define wall junctions.
4. **Weld endpoints** (if not already confirmed) to create coherent wall networks.
5. **Trace rooms** (if not already confirmed) to identify enclosed spaces and boundaries (`room_boundaries`).
6. **Build floor slabs** using `room_boundaries` and validated wall network.
7. **Publish** the final deliverable after all artifacts are confirmed.

## Retrieved Lessons
- **construct-floor-plan-model**: Structural integration of wall and room data to produce floor slabs.
- **sequential-integration-of-structural-and-spatial-components**: Workflow coordination to ensure all dependencies are resolved before final output.
- **dependency-fp08-r02**: Validated sequence of steps (`trace_rooms` → `build_floor_slabs`) to produce `floor_slabs` when `assembled_plan` and `metric_mosaic` are available.

## Execution Checklist
- **Inspect**: Confirm `floor_slabs` are not already in the inventory.
- **Extract wall axes** (if missing): `extract_wall_axes` → produces `wall_axes`.
- **Split intersections** (if missing): `split_intersections` → produces `split_axes`.
- **Weld endpoints** (if missing): `weld_endpoints` → produces `wall_network`.
- **Trace rooms** (if missing): `trace_rooms` → produces `room_boundaries`.
- **Build floor slabs**: `build_floor_slabs` → produces `floor_slabs`.
- **Publish**: `publish` → confirms deliverable acceptance.

## Cautions
- **Redundant processing**: Do not repeat `build_floor_slabs` if `floor_slabs` are already confirmed.
- **Dependency order**: Ensure `trace_rooms` is completed before `build_floor_slabs` to obtain `room_boundaries`.
- **Resource constraints**: Use remaining work units efficiently; avoid unnecessary steps.
- **Inventory validation**: Only proceed with `build_floor_slabs` if `room_boundaries` and `wall_network` are confirmed.

Current observations and environment feedback always override this skill.