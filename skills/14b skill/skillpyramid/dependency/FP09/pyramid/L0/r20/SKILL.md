---
name: dependency-fp09-r20
description: |
  Provisional Skill: Floor Slab Delivery Workflow
---

### Provisional Skill: Floor Slab Delivery Workflow

**Supported Rules**  
1. **Required Sequence for Floor Slabs**:  
   - To deliver floor slabs for enclosed rooms, first execute `weld_endpoints` to form a connected wall network (`wall_network`).  
   - Use `trace_rooms` to identify room boundaries (`room_boundaries`) based on the assembled plan.  
   - Apply `build_floor_slabs` to generate the required output (`floor_slabs`).  
   - Confirm all required artifacts (`floor_slabs`, `room_boundaries`, `assembled_plan`) are present before calling `publish`.  

2. **Starting Stock Context**:  
   - Pre-existing outputs (`assembled_plan`, `split_axes`, `wall_axes`, `east_metric`, `west_metric`) were already available, bypassing earlier calibration/stitching steps.  

**Applicability**  
- This workflow applies when the starting stock includes a registered plan (`assembled_plan`) and wall axes data, with the goal of generating room-specific floor slabs.  

**Unresolved Cases**  
- **Untested Possibilities**:  
  - Could `trace_rooms` be deferred until after `build_floor_slabs`? (Not ruled out; this instance’s success does not confirm ordering constraints.)  
  - Might `weld_endpoints` be redundant if `wall_network` already exists in starting_stock? (Unconfirmed; this instance’s starting_stock did not include `wall_network`.)  

**Evidence from Trajectory R20**  
- Observations confirm that `weld_endpoints` → `trace_rooms` → `build_floor_slabs` → `publish` completed the task successfully.  
- The process_score progression (0.25 → 0.5 → 0.75 → 1.0) aligns with completing required operations in sequence.  

**Alternative Explanations**  
- Other sequences (e.g., `split_intersections` → `weld_endpoints`) might achieve the same result but were not tested here.  
- The absence of `calibrate_mosaic` or `stitch_sheets` in the workflow suggests the starting_stock already provided a calibrated, assembled plan.
