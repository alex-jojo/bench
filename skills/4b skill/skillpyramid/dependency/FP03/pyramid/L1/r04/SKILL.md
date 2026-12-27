---
name: dependency-fp03-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The required output `walls_with_openings` was not generated in the trajectory, indicating that the processing step `cut_openings` was either omitted or failed. The observations confirm that `cut_openings` was not executed, as no output from this tool appears in the available_outputs list after step 5.  

# Resolve Door Positions and Wall Processing

## Purpose
Ensure door positioning and wall processing workflows align with required outputs, leveraging shared tools for efficiency.

## When to Use
When wall axes, split intersection axes, and wall solids are available to define door placement and wall modifications.

## Inputs / Expected Context
- wall_axes: Extracted wall axes from the plan
- split_axes: Split intersection axes for precise alignment
- wall_solids: Wall structures for opening placement
- door_positions: Precomputed door locations from resolve-door-positions

## Workflow
1. Verify wall_axes and split_axes are available in the inventory
2. [reuse skill: resolve-door-positions | when: wall_axes and split_axes available | provides: door_positions]
3. Use door_positions to align wall openings with scheduled door locations
4. Apply cut_openings to modify wall_solids using door_positions
5. Generate walls_with_openings output for subsequent processing
6. Continue with split_intersections, weld_endpoints, trace_rooms, and build_floor_slabs

## Verification
Check that door_positions is produced and confirmed in the inventory after step 2, and that walls_with_openings is generated in step 5.

## Constraints / Guardrails
- Requires wall_axes and split_axes to be available before step 2
- Requires wall_solids to be present before step 4
- Single-use tool; cannot repeat cut_openings with missing inputs
- Cannot proceed without valid wall_solids context

## Output
walls_with_openings: Walls modified to include scheduled door openings
