---
name: dependency-fp03-r20
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
To produce `floor_slabs` for enclosed rooms, the workflow requires:  
1. **`weld_endpoints`** to generate `wall_network` (observed in trajectory `R20`, step 1).  
2. **`resolve-door-positions`** to align wall axes with door openings in model coordinates (observed in trajectory `R20`, step 2).  
3. **`trace_rooms`** to derive `room_boundaries` (observed in trajectory `R20`, step 3).  
4. **`build_floor_slabs`** to generate `floor_slabs` (observed in trajectory `R20`, step 4).  

**Supported Rules:**  
- `build_floor_slabs` is a required output for the work order, validated by its inclusion in `available_outputs` after step 4.  
- `trace_rooms` and `weld_endpoints` are prerequisites for `build_floor_slabs`, as their outputs (`room_boundaries`, `wall_network`) are required for the final publication.  
- `resolve-door-positions` is explicitly required to align door openings with wall axes, ensuring accurate placement of doors in the model.  

**Untested Possibility:**  
Could `build_floor_slabs` be executed without `trace_rooms` or `weld_endpoints`? The evidence does not rule this out; the trajectory assumes these steps are necessary, but alternative paths (e.g., direct use of `assembled_plan` or `split_axes`) are not tested.  

**Alternative Explanation:**  
The successful publication (`task_success`: true) could rely on `assembled_plan` or `split_axes` being sufficient for floor slab generation, though the trajectory explicitly uses `room_boundaries` and `wall_network`. This highlights that multiple inputs might theoretically suffice, but the observed workflow is one valid path.  

**Citation:** Trajectory `R20` (steps 1–4), observations from `available_outputs` and `process_score` (0.25 → 1.0).

# Resolve Door Positions

## Purpose
Locate door openings within wall structures using predefined axes and intersection data.

## When to Use
When wall axes and split intersection axes are available to define door placement in model coordinates.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Generate door_positions output for subsequent processing
4. Apply `trace_rooms` to derive `room_boundaries`
5. Use `weld_endpoints` to generate `wall_network`
6. Execute `build_floor_slabs` to produce `floor_slabs`

## Verification
Check that door_positions is produced and confirmed in the inventory after execution.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available
- Single-use tool; cannot be repeated with missing inputs
- Cannot be used without valid wall_solids context

## Output
door_positions: Scheduled door openings aligned with wall structures in model coordinates
