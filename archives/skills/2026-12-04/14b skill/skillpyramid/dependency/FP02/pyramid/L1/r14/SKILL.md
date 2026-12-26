---
name: dependency-fp02-r14
description: |
  Provisional Skill: Wall Model Construction with Openings (Revised)
---

### Provisional Skill: Wall Model Construction with Openings

**Supported Rule:**  
To deliver `walls_with_openings`, reuse the atomic sequence `extrude-walls-cut-openings-sequence` after building wall footprints. Confirm inventory includes `wall_network` and `door_positions` from starting_stock. Ensure `walls_with_openings` is in inventory before finalizing with `publish`.

**Applicability:**  
- **Required Order:**  
  `build_wall_footprints` → [reuse skill: extrude-walls-cut-openings-sequence | when: wall_network and door_positions available | provides: walls_with_openings] → `publish`  
  (Trajectory R14, steps 1–5 with sequence abstraction).  
- **Preconditions:**  
  Starting_stock must include `assembled_plan`, `wall_network`, `split_axes`, and `door_positions` (as in R14).  

**Unresolved Cases:**  
- **Untested Possibilities:**  
  Could `resolve_door_positions` be deferred until after `extrude_walls`? (Not tested here; R14 resolved positions before extrusion).  
  Might `stitch_sheets` or `calibrate_mosaic` be required if `assembled_plan` were missing? (Not applicable here).  

**Evidence-Ruled-Out Scenarios:**  
- Repeating operations (e.g., rerunning `build_wall_footprints` after completion) voids the candidate (per common_instructions).  
- Submitting before `walls_with_openings` is confirmed in inventory (R14 only published after step 4).  

**Alternative Explanations:**  
Other sequences (e.g., using `trace_rooms` first) might work if starting_stock differs, but this trajectory confirms the above workflow.
