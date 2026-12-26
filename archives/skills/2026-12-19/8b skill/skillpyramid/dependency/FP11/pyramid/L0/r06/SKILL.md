---
name: dependency-fp11-r06
description: |
  Provisional Skill: **Resolving Door Positions Requires Wall Axes and Assembled Plan**
---

### Provisional Skill: **Resolving Door Positions Requires Wall Axes and Assembled Plan**

#### **Established Observations**  
The trajectory (R06) demonstrates that calibrating fragments (`calibrate_west_sheet`), stitching sheets (`stitch_sheets`), and extracting wall axes (`extract_wall_axes`) are prerequisites for publication. However, the **`door_positions`** output—required for the deliverable—was absent when `publish` was invoked. The available outputs at failure included `assembled_plan` and `wall_axes`, but not `door_positions`. This confirms that **`resolve_door_positions`** must be executed after `extract_wall_axes` and `stitch_sheets` to produce the required output.  

#### **Untested Possibility vs. Ruled-Out Cases**  
- **Untested possibility**: Could `door_positions` be derived from `assembled_plan` alone without explicitly resolving them?  
  - **Uncertain**: The trajectory does not test this. The failure to publish may stem from missing `door_positions`, but alternative workflows (e.g., deriving positions from `assembled_plan` via another tool) remain unexplored.  
- **Ruled out**: The absence of `door_positions` in the inventory at publication time definitively invalidates the possibility of completing the deliverable without this output.  

#### **Applicability and Limitations**  
This skill applies when the target deliverable requires `door_positions`, and the workflow includes `assembled_plan` and `wall_axes`. However, it does **not** establish that `resolve_door_positions` is always mandatory (e.g., in cases with no doors). A single failure does not confirm an "always" rule.  

#### **Citation**  
Trajectory R06 (step 4) shows publication rejection due to missing `door_positions`, confirming the necessity of `resolve_door_positions` in this context.
