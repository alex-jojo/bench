---
name: dependency-fp07-r20
description: |
  Resolve door positions by leveraging a prepared wall network and room boundaries as prerequisites.
---

### Skill: Resolving Door Positions Requires Wall Network and Room Boundaries  
**Supported Rules**:  
- **Dependent Processing**: `resolve_door_positions` requires prior completion of `wall-network-preparation` (to produce `wall_network`, `wall_footprints`, and `room_boundaries`). This sequence establishes the spatial framework for aligning door positions with walls and rooms.  
- **Inventory Sufficiency**: The trajectory demonstrates that `door_positions` can be resolved without needing `wall_solids` or `cut_openings`, as the task succeeded using only `wall_network`, `wall_footprints`, and `room_boundaries` from the preparation sequence.  

**Unresolved Cases**:  
- **Alternative Pathways**: It remains untested whether `resolve_door_positions` could succeed without `room_boundaries` (e.g., if room boundaries are inferred differently).  
- **Tool Reordering**: The sequence of `wall_network_preparation` before `resolve_door_positions` was critical here; deviations might fail if dependencies are not met.  

**Citations**:  
- Trajectory `R20` confirms `door_positions` was generated after `wall_network_preparation` (steps 1–4).  
- The absence of `wall_solids` or `cut_openings` in the final inventory validates that these steps were unnecessary for this task.

[reuse skill: wall-network-preparation | when: assembled_plan and wall_axes are available | provides: wall_network, wall_footprints, room_boundaries]

## Purpose
Resolve door positions by leveraging a prepared wall network and room boundaries as prerequisites.

## When to Use
After completing `wall_network_preparation` and having access to `assembled_plan` and `wall_axes`.

## Inputs / Expected Context
- `assembled_plan` (from stitching fragmented sheets)
- `wall_axes` (extracted from the plan)
- Output from `wall_network_preparation` (provides `wall_network`, `wall_footprints`, `room_boundaries`)

## Workflow
1. **Reuse Wall Network Preparation**: Leverage `wall-network-preparation` to obtain `wall_network`, `wall_footprints`, and `room_boundaries` from `assembled_plan` and `wall_axes`.  
2. **Resolve Door Positions**: Apply `resolve_door_positions` to align door placements with the prepared wall network and room boundaries.

## Verification
Confirm the presence of `wall_network`, `wall_footprints`, `room_boundaries`, and `door_positions` in the inventory after execution.

## Constraints / Guardrails
- Must be executed after `wall_network_preparation` completes successfully.
- Requires `assembled_plan` and `wall_axes` as foundational inputs.
- Cannot be used independently of the wall network preparation sequence.

## Output
- `door_positions` (aligned door placements)
