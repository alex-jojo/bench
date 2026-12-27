---
name: dependency-fp01-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `walls_with_openings` was not generated because the `cut_openings` tool was never invoked, despite being the only process that directly produces this output. The trajectory’s steps (resolve_door_positions, trace_rooms, build_floor_slabs) do not align with the required deliverable, which explicitly depends on `cut_openings` to create walls_with_openings.  

**Observations:**  
- The `publish` action failed (`task_success: false`), indicating the required output was missing.  
- `walls_with_openings` is not in the final `available_outputs`, confirming it was not generated.  
- The `cut_openings` tool, which is the sole producer of `walls_with_openings`, was not used in the steps.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Could `walls_with_openings` be derived indirectly (e.g., via `stitch_sheets` or `extrude_walls`)? No tool in the trajectory produces `walls_with_openings` except `cut_openings`.  
- **Rules Out:** `walls_with_openings` cannot be achieved without `cut_openings`, as no other process generates it.  

**Alternative Explanations:**  
- The `cut_openings` tool might have been skipped due to resource constraints (e.g., work units), but the trajectory’s `work_units` remained sufficient (12 initially, 9 remaining).  
- The `publish` failure could also stem from incomplete dependencies (e.g., missing `wall_solids`), but `wall_solids` was not required for `walls_with_openings`.  

**Applicability:**  
This skill applies to work orders where `walls_with_openings` is required, and the `cut_openings` tool is unavailable or uninvoked. Future steps must explicitly call `cut_openings` after `resolve_door_positions` and `extrude_walls` to generate the required output.

# Wall Modification Dependency

## Purpose
Provide a reusable capability to ensure `cut_openings` is properly invoked when modifying walls and generating openings.

## When to Use
When the `cut_openings` tool is required to generate `walls_with_openings` but was not explicitly called in the trajectory.

## Inputs / Expected Context
- Door positions and wall axes
- Wall solids and floor slabs
- Required output: `walls_with_openings`

## Workflow
1. [reuse skill: wall_modification | when: resolve_door_positions | provides: resolve_door_positions]
2. [reuse skill: wall_modification | when: cut_openings | provides: cut_openings]
3. [reuse skill: wall_modification | when: build_floor_slabs | provides: build_floor_slabs]

## Verification
Confirm that `walls_with_openings` is present in the inventory and that `cut_openings` was invoked through the `wall_modification` skill.

## Constraints / Guardrails
- Cannot repeat completed wall processing steps.
- Requires valid door positions, wall solids, and floor slabs for accurate modifications.
- Must follow the sequence of resolving openings before cutting them.

## Output
Ensured invocation of `cut_openings` to generate `walls_with_openings`, with dependencies aligned to the `wall_modification` skill.
