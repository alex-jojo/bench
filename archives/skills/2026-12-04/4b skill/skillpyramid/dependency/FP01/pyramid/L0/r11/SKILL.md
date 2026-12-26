---
name: dependency-fp01-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that calibrating fragments (east/west sheets) and stitching them into an assembled plan is sufficient to generate `assembled_plan` and `source_sheets`, but **cutting openings** in wall solids is **required** to produce the critical output `walls_with_openings` for successful publication.  

**Observed Conditions:**  
- `calibrate_east_sheet` and `calibrate_west_sheet` were executed, producing `east_metric` and `west_metric`.  
- `stitch_sheets` was used to create `assembled_plan`, but `walls_with_openings` was not generated.  
- `publish` failed because `walls_with_openings` was missing from the inventory.  

**Tested Possibility:**  
The evidence rules out the possibility that `assembled_plan` alone satisfies the deliverable. The required output `walls_with_openings` depends on `cut_openings`, which was not performed in this trajectory.  

**Untested Possibility:**  
It is untested whether `trace_rooms` or `extract_wall_axes` could indirectly enable `cut_openings` without explicitly calling the tool. Alternative explanations include missing intermediate steps (e.g., `extrude_walls` before `cut_openings`).  

**Applicability:**  
The skill applies to workflows where `walls_with_openings` is required, necessitating `cut_openings` after `stitch_sheets`. This aligns with the task’s target of "Deliver the walls with all scheduled openings cut."  

**Unresolved Case:**  
The trajectory’s failure to execute `cut_openings` highlights a gap in the workflow, but the exact sequence of tools (e.g., `extrude_walls` → `cut_openings`) remains unverified in this instance.
