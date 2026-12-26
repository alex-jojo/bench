---
name: dependency-fp01-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that calibrating fragments (e.g., `calibrate_west_sheet`, `stitch_sheets`) and extracting wall axes (`extract_wall_axes`) are insufficient to produce the required deliverable (`floor_slabs`). The `build_floor_slabs` tool must be explicitly used to generate the output, as its absence in this instance rules out alternative pathways like stitching or calibrating alone.  

**Supported Rules:**  
- **Calibration and stitching** (e.g., `calibrate_west_sheet`, `stitch_sheets`) produce intermediate outputs (e.g., `west_metric`, `assembled_plan`) but do not fulfill the target output (`floor_slabs`).  
- **Publication rejection** occurs when the required artifact (`floor_slabs`) is missing, even if other outputs are present.  
- **Tool specificity**: `build_floor_slabs` is the only tool that produces `floor_slabs`, and its omission voids the candidate.  

**Un-tested Possibility:**  
Could `trace_rooms` or `extrude_walls` indirectly enable `floor_slabs` via unrecorded dependencies? The evidence does not confirm or deny this, as the trajectory did not include these steps.  

**Alternative Explanations:**  
- The `publish` failure might stem from incomplete workflows (e.g., missing `wall_solids` or `door_positions`) rather than `floor_slabs` absence.  
- The `build_floor_slabs` tool might require additional inputs (e.g., `room_boundaries`) not explicitly used in this instance.  

**Trajectory ID:** R06  
**Observations:**  
- `floor_slabs` not produced.  
- `publish` rejected despite `assembled_plan` and `wall_axes` being available.  
- `build_floor_slabs` never called.
