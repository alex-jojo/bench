---
name: dependency-fp12-r09
description: |
  Completes the model by extruding walls and cutting openings with resolved door positions
---

### Provisional Skill: Completing the Model Requires Extruding Walls and Cutting Openings

**Purpose**  
Finalize the model by generating wall solids, scheduling door openings, and ensuring structural completeness.

**When to Use**  
After wall networks are welded and split, and room boundaries are traced. Requires wall solids as foundational geometry.

**Inputs / Expected Context**  
- `assembled_plan` (from `stitch_sheets`)  
- `metric_mosaic` (from `calibrate_mosaic`)  
- `source_sheets` (from `calibrate_east_sheet` and `calibrate_west_sheet`)  
- `wall_network` (from `weld_endpoints` or `split_intersections`)  
- `room_boundaries` (from `trace_rooms`)  

**Workflow**  
1. **Extrude Walls:** Use `extrude_walls` to generate `wall_solids` from the wall network.  
2. **Resolve Door Positions:** [reuse skill: resolve-door-positions | when: wall network is complete | provides: door_positions] to calculate precise opening placements.  
3. **Cut Openings:** Apply `cut_openings` to `wall_solids` using `door_positions` to produce `walls_with_openings`.  
4. **Verify Completeness:** Confirm `walls_with_openings` and `door_positions` are in `available_outputs` before proceeding.  

**Verification**  
Check that `walls_with_openings` and `door_positions` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires valid `wall_solids` and `door_positions` as prerequisites.  
- Single-use tool; cannot repeat without invalidating the workflow.  
- Must execute `resolve-door-positions` before `cut_openings` to ensure accurate openings.  

**Output**  
`walls_with_openings` for finalized structural model with door placements.
