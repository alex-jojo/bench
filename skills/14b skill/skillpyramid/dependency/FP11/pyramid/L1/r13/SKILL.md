---
name: dependency-fp11-r13
description: |
  Provisional Skill: Floor Slab Generation for Enclosed Rooms
---

### Provisional Skill: Floor Slab Generation for Enclosed Rooms

**Supported Rule:**  
When the target is to deliver floor slabs for enclosed rooms (e.g., `floor_slabs`), **generate-room-boundaries** must first be applied to produce `room_boundaries` via wall network processing. Once room boundaries are confirmed, **build_floor_slabs** can be executed to produce the required output. This sequence is supported by trajectory **R13**, where these steps succeeded with the following observations:  
- `wall_network` was generated after `weld_endpoints` (step 1).  
- `room_boundaries` were produced by `trace_rooms` (step 2).  
- `floor_slabs` were built directly from `room_boundaries` (step 3).  

**Applicability:**  
This rule applies when the starting inventory includes `wall_axes`, `split_axes`, and `assembled_plan` (as in R13). It assumes wall network topology and room boundaries are prerequisites for floor slab generation.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `extrude_walls` or `cut_openings` be required if wall solids or openings are explicitly needed for slab alignment? (Not tested in R13.)  
- **Evidence-Ruled-Out:** The need for `calibrate_mosaic` or `stitch_sheets` is excluded here, as the starting inventory already included `assembled_plan` and calibration metrics (`east_metric`, `west_metric`).  

**Preserved Alternatives:**  
Other workflows (e.g., using `build_wall_footprints` instead of `weld_endpoints`) are not invalidated but remain untested in this instance.

## Workflow
1. [reuse skill: generate-room-boundaries | when: wall_axes + split_axes + assembled_plan | provides: room_boundaries]
2. Execute `build_floor_slabs` using `room_boundaries` as input

## Verification
Confirm `floor_slabs` exists in inventory after execution
