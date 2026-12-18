---
name: dependency-fp07-r12
description: |
  Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries
---

### Provisional Skill: Door Position Resolution via Wall Network and Room Boundaries

**Supported Rules:**  
1. **Dependency Chain:** `resolve_door_positions` can be executed **after** `weld_endpoints` (produces `wall_network`) and `trace_rooms` (produces `room_boundaries`). This sequence ensures wall connectivity and room enclosures are defined before locating openings.  
   - *Observation:* Trajectory R12 successfully used `resolve_door_positions` after `wall_network` and `room_boundaries` were available (steps 3–6).  

2. **Assembled Plan Calibration:** If `assembled_plan` (from `stitch_sheets`) is already in the inventory, calibrating individual sheets (`calibrate_east_sheet`, `calibrate_west_sheet`) is **unnecessary**.  
   - *Observation:* R12’s starting stock included `assembled_plan` (from `stitch_sheets`), bypassing the need for east/west calibration.  

**Unresolved Cases:**  
- **Alternative Path:** If `assembled_plan` is missing, calibrating fragments (`east_metric`, `west_metric`) might be required before `stitch_sheets`. This was not tested in R12.  
- **Tool Redundancy:** The `calibrate_mosaic` tool (for assembled drawing calibration) was not used in R12. Its necessity depends on whether `assembled_plan` requires further alignment.  

**Evidence Rules Out:**  
- Repeating `resolve_door_positions` (step 6) after `door_positions` was already produced would void the candidate (per "single-use" rule).  
- Skipping `trace_rooms` (step 5) would leave `room_boundaries` missing, making `resolve_door_positions` invalid.  

**Applicability:** Valid for workflows where `assembled_plan` is pre-calibrated. Not generalizable to cases requiring fragment-specific calibration.  

**Trajectory Reference:** R12 (steps 3–6).
