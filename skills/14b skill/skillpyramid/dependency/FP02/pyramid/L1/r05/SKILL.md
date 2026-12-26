---
name: dependency-fp02-r05
description: |
  Provisional Skill for FP02 Room Floors (Trajectory R05)
---

### Provisional Skill for FP02 Room Floors (Trajectory R05)

**Supported Rule:**  
When the target is *"Deliver the floor slab for every enclosed room"* and the required output is `floor_slabs`, the sequence **weld_endpoints → trace_rooms → build_floor_slabs → publish** is valid. This sequence leverages pre-existing `assembled_plan`, `split_axes`, and `wall_axes` in starting_stock to generate `wall_network`, `room_boundaries`, and finally `floor_slabs` for publication.

**Observations:**  
- `weld_endpoints` (producing `wall_network`) was required to establish wall connectivity before tracing rooms.  
- `trace_rooms` (producing `room_boundaries`) depended on the completed `wall_network`.  
- `build_floor_slabs` succeeded only after `room_boundaries` were available.  
- Publication was valid once `floor_slabs` were in the inventory.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Alternative sequences (e.g., reordering `trace_rooms` and `weld_endpoints`) or using different tools (e.g., `build_wall_footprints` instead of `weld_endpoints`) are not ruled out by this trajectory.  
- **Ruled Out:** No evidence supports skipping `weld_endpoints` or `trace_rooms` in this specific workflow.  

**Limitations:**  
This rule applies only to this instance’s starting_stock and target. A single example cannot confirm universal dependencies (e.g., whether `split_axes` is strictly required for `trace_rooms`). Alternative explanations (e.g., `split_axes` derived from another tool) remain plausible.  

**Cited Trajectory:** R05 (task_success: true).

# Wall Opening Fabrication Reuse

## Purpose  
Delegate wall-opening generation to a shared subskill while maintaining room-floor generation logic.

## When to Use  
When wall_solids and door_positions are available, reuse `generate-walls-with-openings` to produce `walls_with_openings` for downstream deliverables requiring wall openings.

## Inputs / Expected Context  
- `wall_solids` (produced by `extrude_walls`)  
- `door_positions` (produced by `resolve_door_positions`)  

## Workflow  
1. Execute `weld_endpoints` to generate `wall_network` from `wall_axes`.  
2. Use `trace_rooms` to identify `room_boundaries` based on `wall_network`.  
3. Run `build_floor_slabs` to create `floor_slabs` from `room_boundaries`.  
4. [reuse skill: generate-walls-with-openings | when: wall_solids and door_positions available | provides: walls_with_openings]  

## Verification  
Confirm `floor_slabs` and `walls_with_openings` are in the inventory before proceeding to publication.  

## Constraints / Guardrails  
- `weld_endpoints` must precede `trace_rooms` (wall_network required for room tracing).  
- `build_floor_slabs` cannot be repeated; reusing it with missing inputs voids the candidate.  
- This skill assumes wall_solids and door_positions are already available via external processes.  

## Output  
`floor_slabs` (room floor slabs) and `walls_with_openings` (wall solids with scheduled openings).
