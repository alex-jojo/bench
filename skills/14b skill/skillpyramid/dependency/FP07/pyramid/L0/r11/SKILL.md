---
name: dependency-fp07-r11
description: |
  Provisional Skill: Door Position Resolution Workflow
---

### Provisional Skill: Door Position Resolution Workflow

**Supported Rules:**
- To resolve door positions (`door_positions`), the workflow must first generate `wall_solids` via `extrude_walls` and then cut openings using `cut_openings`. These steps provide the necessary geometric context for positioning doors.

**Applicability:**
- Observed in **trajectory R11**: The attempt to call `resolve_door_positions` directly after constructing `wall_network` failed (candidate voided). This rules out resolving door positions without prior wall solidification and opening cuts. The required inputs for `resolve_door_positions` likely depend on `walls_with_openings`, which necessitates `extrude_walls` → `cut_openings`.

**Unresolved Cases:**
- Alternative paths (e.g., resolving door positions from `wall_network` alone) remain untested. The failure in R11 does not definitively prove such paths are invalid, but the evidence strongly suggests they are not viable here.

**Key Observations:**
- Trajectory R11 failed at step 6 (`resolve_door_positions`) after completing `wall_network` but missing `wall_solids` and `walls_with_openings`.
- The `cut_openings` tool (producing `walls_with_openings`) was never invoked, indicating a missing prerequisite for door positioning. 

**Actionable Insight:**
- Always prioritize `extrude_walls` → `cut_openings` before `resolve_door_positions` when generating door-position data.
