---
name: dependency-fp07-r14
description: |
  Create walls with openings by reusing the wall-network-preparation skill and adding door position resolution and cutting operations.
---

# Dependency-fp07-r14: Walls with Openings  

## Purpose  
Generate walls with openings by reusing the wall-network-preparation skill and adding door position resolution and cutting operations.  

## When to Use  
When producing `walls_with_openings` from existing wall solids, requiring room boundaries and door positions as prerequisites.  

## Inputs / Expected Context  
- `assembled_plan` (from stitching fragmented sheets)  
- `wall_axes` (extracted from the plan)  
- `wall_solids` (pre-existing wall structures)  

## Workflow  
1. **[reuse skill: wall-network-preparation | when: split_intersections, weld_endpoints, build_wall_footprints, trace_rooms | provides: split_axes, wall_network, wall_footprints, room_boundaries]**  
2. **`resolve_door_positions`** to determine door locations using `room_boundaries` (produced by the shared sequence).  
3. **`cut_openings`** on `wall_solids` using `door_positions` (from step 2) to finalize openings in walls.  

## Verification  
Confirm the presence of `walls_with_openings` in the inventory after execution.  

## Constraints / Guardrails  
- Requires `assembled_plan`, `wall_axes`, and `wall_solids` as foundational inputs.  
- Cannot operate without `room_boundaries` or `door_positions`.  
- Must follow the exact order of operations; skipping steps breaks the workflow.  

## Output  
- `walls_with_openings` (walls with door openings)
