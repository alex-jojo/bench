---
name: dependency-fp05-r07
description: |
  Provisional Skill: **Room Floor Slab Workflow**
---

### Provisional Skill: **Room Floor Slab Workflow**

**Supported Rules:**  
- To deliver `floor_slabs`, the workflow must include:  
  1. Calibrating both east and west fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric` and `west_metric`.  
  2. [reuse skill: wall-network-preparation | when: assembled_plan available | provides: wall_network]  
  3. Tracing enclosed rooms (`trace_rooms`) to produce `room_boundaries`.  
  4. Building floor slabs (`build_floor_slabs`) using `room_boundaries` as input.  

**Applicability:**  
- Observed in **trajectory R07**: Calibration completed, but `floor_slabs` were not generated before submission. The attempt to `publish` failed because `floor_slabs` were missing from the inventory. The required output `floor_slabs` depends on `room_boundaries`, which requires `trace_rooms` (not executed in R07).  

**Unresolved Cases:**  
- **Untested possibility**: Whether `trace_rooms` is strictly required for `room_boundaries` (trajectory R07 skipped this step).  
- **Evidence rules out**: Publishing without `floor_slabs` in inventory (R07’s failed submission confirms this).  

**Alternative Explanations:**  
- If `trace_rooms` or `build_floor_slabs` were omitted due to missing inputs (e.g., incomplete wall network), the task would still fail.  

**Cited Trajectory:**  
- **R07**: Calibration completed but `floor_slabs` missing; `publish` rejected.
