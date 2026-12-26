---
name: dependency-fp03-r15
description: |
  Provisional Skill: Resolve Door Positions for Publication
---

### Provisional Skill: Resolve Door Positions for Publication

**Supported Rule**:  
To deliver the scheduled door positions in model coordinates (`door_positions`), the `resolve_door_positions` tool **must be executed** before publication. This step is required to generate the target output, as confirmed by the rejected publication attempt in trajectory **R15** (step 4), which occurred despite completing `split_intersections`, `weld_endpoints`, and `build_wall_footprints`.

**Applicability**:  
- The `resolve_door_positions` tool is the **only producer** of `door_positions`, which is the required output for this work order.  
- The trajectory shows that publication failed because `door_positions` was not in the confirmed inventory (available_outputs did not include it after step 3).  

**Unresolved Cases**:  
- Whether `resolve_door_positions` depends on prior steps (e.g., `wall_network` or `wall_footprints`) is untested in this trajectory.  
- Alternative paths (e.g., skipping `split_intersections` or `weld_endpoints`) are not ruled out but remain unvalidated.  

**Observations from R15**:  
- `resolve_door_positions` was **not executed**, leading to missing `door_positions` in the inventory.  
- Publication was rejected, confirming that the required output was absent.  

**Actionable Insight**:  
Future tasks in this instance should prioritize `resolve_door_positions` immediately after generating `wall_network` or `wall_footprints` to ensure `door_positions` is available for publication.

# Trace Rooms for Room Boundaries

## Purpose
Identify enclosed rooms and their boundaries using a processed wall network to prepare for floor slab construction.

## When to Use
When a wall network (`wall_network`) is available and room boundaries (`room_boundaries`) are required as input for `build_floor_slabs`.

## Inputs / Expected Context
- Confirmed `wall_network` from prior wall processing steps (e.g., `weld_endpoints`).

## Workflow
1. [reuse skill: trace-rooms-for-room-boundaries | when: wall_network is confirmed | provides: room_boundaries]
2. Execute `resolve_door_positions` using the available `wall_network` or `wall_footprints` to generate `door_positions`.

## Verification
Confirm `door_positions` is present in the inventory after execution.

## Constraints / Guardrails
- Repeating `resolve_door_positions` on the same input voids the candidate.
- Requires a valid `wall_network` or `wall_footprints` input; invalid geometry may produce incorrect positions.

## Output
`door_positions` artifact required for publication.
