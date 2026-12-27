---
name: dependency-fp09-r19
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that calibrating fragments (east_sheet, west_sheet), stitching sheets into an assembled plan, extracting wall axes, and splitting intersections are critical steps for preparing the floor-plan model. However, the absence of resolving door positions (via `resolve_door_positions`) and ensuring all scheduled openings are incorporated into the wall solids (via `cut_openings`/`resolve_door_positions`) rules out the final publication as complete.  

**Supported Rules:**  
- **Calibration of fragments** (east/west) and **stitching** are necessary for assembling the plan.  
- **Extracting wall axes** and **splitting intersections** are required for defining wall networks.  
- **Publication** is only valid when all artifacts (including door openings) are confirmed in the inventory.  

**Untested Possibility:**  
The rejection of the final publication does not confirm whether resolving door positions (via `resolve_door_positions`) or incorporating openings into walls (via `cut_openings`) would have made the deliverable acceptable.  

**Unresolved Case:**  
The trajectory ends without resolving door positions, leaving the necessity of this step unverified. The required output `complete_model` depends on scheduled door openings, but the evidence does not confirm whether this step was omitted or failed.  

**Citation:** Trajectory `R19` (instance `FP09`), steps 1–4, and the rejected publication.
