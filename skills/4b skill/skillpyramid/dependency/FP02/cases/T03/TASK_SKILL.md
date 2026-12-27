# Construct Room Floors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing architectural data and required processing steps.

## Possible Strategies
1. Trace room boundaries to identify enclosed spaces.
2. Use the wall network data to construct floor slabs directly.
3. Ensure all required outputs (floor_slabs) are confirmed in the inventory before publication.

## Retrieved Lessons
- **trace_rooms**: Identify room boundaries to define floor slab regions.
- **build_floor_slabs**: Generate floor slabs using wall network and room boundary data.
- **weld_endpoints**: Ensure wall network coherence before floor slab construction.

## Execution Checklist
1. **Inspect** the current inventory to confirm available outputs (e.g., `wall_network`, `split_axes`, `assembled_plan`).
2. **Trace rooms** (`trace_rooms`) to extract room boundaries (`room_boundaries`).
3. **Build floor slabs** (`build_floor_slabs`) using the wall network and room boundaries.
4. **Verify** that `floor_slabs` is confirmed in the inventory.
5. **Publish** the final deliverable (`publish`) only when all artifacts are confirmed.

## Cautions
- Requires valid room boundaries and wall network data.
- Resource constraints (work units, call limits) may limit parallel processing.
- Do not repeat completed operations or skip required steps (e.g., `trace_rooms` before `build_floor_slabs`).

Current observations and environment feedback always override this skill.