---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.
```
**Critical Dependency Rules:**
1. **Prerequisite Verification:** Before executing any processing step, use `inspect()` to confirm all input dependencies are present in `available_outputs`. Structural operations (walls/floors) must complete before detailing steps.
2. **Walls_with_openings Sequence:** To produce `walls_with_openings`, strictly execute:  
   `extrude_walls` (→ `wall_solids`) → `resolve_door_positions` (→ `door_positions`) → `cut_openings` (requires both `wall_solids` and `door_positions`). Ignore unused starting_stock elements.
3. **Publish Guardrails:** Before `publish()`, confirm:  
   - `walls_with_openings` exists (via the above sequence)  
   - `floor_slabs` exists (requires explicit `build_floor_slabs` execution, even if `room_boundaries`/`wall_footprints` are present)  
   - `door_positions` is explicitly generated via `resolve_door_positions`.
4. **Explicit Execution Required:** Do not assume outputs like `floor_slabs` are automatically generated. If `room_boundaries` or `wall_footprints` are present, `build_floor_slabs` must be explicitly called before submission.
```
