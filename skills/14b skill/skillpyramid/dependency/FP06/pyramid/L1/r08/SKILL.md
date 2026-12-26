---
name: dependency-fp06-r08
description: |
  Provisional Skill: Wall Model Construction Workflow
---

### Provisional Skill: Wall Model Construction Workflow

**Supported Rules:**
- **Stitching & Calibration:** `stitch_sheets` (to combine fragments) and `calibrate_mosaic` (to align the plan) are required prerequisites for geometric processing. Observed in trajectory **R08** (steps 1–2), these steps successfully produced `assembled_plan` and `metric_mosaic`.
- **Axis Network Preparation:** [reuse skill: wall-axis-network-construction | when: wall network needed | provides: connected wall network] (steps 3–5 in R08) establishes a valid wall axis network (`wall_network`). This sequence is confirmed by the inventory updates and process_score increments.

**Applicability:**
- To achieve the target `walls_with_openings`, the required pipeline is:  
  `extrude_walls` (to generate `wall_solids`) → `resolve_door_positions` (to locate openings) → `cut_openings` (final output).  
  This sequence was **not executed** in R08, where `trace_rooms` (unrelated to openings) was attempted instead, causing a void.

**Unresolved Cases:**
- **Untested Possibility:** Whether `extrude_walls` depends on `wall_network` (produced in step 5 of R08). This dependency is inferred but not validated in the trajectory.
- **Evidence-Ruled-Out Path:** `trace_rooms` is irrelevant for `walls_with_openings`. Its failure in R08 confirms it is not part of the required workflow.

**Alternative Explanations:**  
The failure in R08 may stem from missing `extrude_walls` (requires `wall_network` from step 5) or incorrect ordering of operations. Future tasks should prioritize `extrude_walls` → `resolve_door_positions` → `cut_openings` after axis network completion.
