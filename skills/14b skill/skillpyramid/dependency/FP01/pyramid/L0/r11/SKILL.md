---
name: dependency-fp01-r11
description: |
  Provisional Skill: Assembling Wall Models with Scheduled Openings
---

### Provisional Skill: Assembling Wall Models with Scheduled Openings

**Supported Rules:**
- **Publishing requires full wall model completion**: The attempt to `publish` in trajectory R11 failed because the required output `walls_with_openings` was not yet available. This establishes that publication is contingent on completing all processing steps necessary to generate the target deliverable, including wall construction and openings.
- **Calibration and stitching are prerequisites for plan assembly**: The successful execution of `calibrate_east_sheet`, `calibrate_west_sheet`, and `stitch_sheets` produced `assembled_plan`, confirming these steps are required to align drawing fragments before further processing.

**Applicability:**
- To deliver `walls_with_openings`, the sequence must include:  
  1. `build_wall_footprints` (to create wall footprints),  
  2. `extrude_walls` (to generate wall solids),  
  3. `resolve_door_positions` (to locate openings),  
  4. `cut_openings` (to finalize walls_with_openings).  
  These steps were unexecuted in R11, leading to publication failure.

**Unresolved Cases:**
- **Alternative paths**: The trajectory does not test whether `trace_rooms` or `extract_wall_axes` might be required for wall footprint generation. These could be dependencies not ruled out by the evidence.  
- **Resource constraints**: The example does not clarify if insufficient work units or calls could block completion of the full sequence, though the initial resource allocation (12 work units) suggests capacity was available.

**Observations from R11:**
- `publish` failed at step 4 because `walls_with_openings` was missing from `available_outputs`.  
- `assembled_plan` was confirmed, but no subsequent steps toward wall construction were taken.  
- The evidence rules out premature publication but does not confirm the full sequence of wall-building steps as required.
