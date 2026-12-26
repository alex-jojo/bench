---
name: dependency-fp07-r16
description: |
  Provisional Skill: Floor-Plan Model Completion
---

### Provisional Skill: Floor-Plan Model Completion

**Supported Rules:**  
- **Pipeline First:** `wall-network-and-room-boundary-processing-pipeline` must be executed before `build_floor_slabs` to define room boundaries, as observed in trajectory R16 (step 1).  
- **Build Floor Slabs After Room Boundaries:** `build_floor_slabs` depends on `room_boundaries` (produced by the pipeline) to generate slabs, confirmed in R16 (steps 1–2).  
- **Resolve Door Positions Before Cutting Openings:** `resolve_door_positions` (step 3) is required to locate openings before `cut_openings` (step 4) can modify wall solids.  
- **Publish When Required Outputs Are Complete:** Submission via `publish` succeeds only when `floor_slabs` and `walls_with_openings` are in the inventory (R16 step 5).  

**Applicability:**  
- This sequence applies to work orders targeting `complete_model` with room floors and walls with openings.  
- Assumes `wall_solids` (from starting_stock) are pre-generated, avoiding redundant `extrude_walls`.  

**Unresolved Cases:**  
- **Untested Alternatives:** Could `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? Not ruled out here.  
- **Dependencies on Starting Stock:** If `wall_solids` were absent, `extrude_walls` would be mandatory (not tested in R16).  
- **Order Flexibility:** Could `resolve_door_positions` and `cut_openings` be reordered? Not confirmed; R16’s success depends on their current sequence.  

**Observations from R16:**  
- Reuse of `wall-network-and-room-boundary-processing-pipeline` (which includes `trace_rooms`) was sufficient for acceptance.  
- Reuse of `wall_solids` from starting_stock avoided unnecessary processing.  

**Alternative Explanations Preserved:**  
- Other paths (e.g., recalibrating fragments via `calibrate_east_sheet`/`calibrate_west_sheet`) might be valid if `assembled_plan` were incomplete.  
- `split_intersections` or `weld_endpoints` might be required in cases with complex wall networks.

## Workflow
1. [reuse skill: wall-network-and-room-boundary-processing-pipeline | when: wall_axes and assembled_plan available | provides: room_boundaries]
2. `build_floor_slabs` (requires `room_boundaries` from pipeline)
3. `resolve_door_positions`
4. `cut_openings` (requires `wall_solids` from starting_stock)

## Inputs / Expected Context
- wall_axes (from extract_wall_axes)
- assembled_plan (from stitch_sheets)
- wall_solids (from starting_stock)

## Verification
Confirm `floor_slabs` and `walls_with_openings` are present in inventory before submission. Ensure `room_boundaries` is produced by the reused pipeline.

## Constraints / Guardrails
- Cannot be reused if the pipeline has already been completed (single-use processing)
- Requires wall_axes, assembled_plan, and wall_solids as prerequisites
- Does not include calibration, stitching, or door positioning logic
