---
name: dependency-fp02-r01
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates a sequence of operations to resolve door positions in model coordinates, leveraging calibrated assemblies, wall axes, and networked walls. Key steps include calibrating the mosaic (`calibrate_mosaic`), extracting wall axes (`extract_wall_axes`), splitting intersections (`split_intersections`), welding endpoints (`weld_endpoints`), and resolving door positions (`resolve_door_positions`). These steps are necessary to generate the required output `door_positions` and validate the final publication.  

**Observed Rules:**  
1. **Calibration of the mosaic** (`calibrate_mosaic`) is required to align fragments (e.g., `assembled_plan` and `metric_mosaic`) before resolving door positions.  
2. **Wall axes and split axes** (`split_intersections`, `extract_wall_axes`) are prerequisites for resolving door positions, as they define the structural framework.  
3. **Welding endpoints** (`weld_endpoints`) ensures coherent wall networks, which are critical for accurate door placement.  

**Tested Possibility:**  
The use of `calibrate_mosaic` (rather than `calibrate_east_sheet` or `calibrate_west_sheet`) is supported by the trajectory, as `assembled_plan` and `metric_mosaic` are available in the inventory, confirming that mosaic calibration suffices for this task.  

**Untested Possibility:**  
An alternative calibration method (e.g., isolating east/west sheets) could theoretically achieve the same result, but the evidence does not confirm or rule this out. The trajectory assumes mosaic calibration is sufficient, leaving open the possibility that fragment-specific calibrations might also work.  

**Alternative Explanation:**  
The success of `resolve_door_positions` depends on the availability of `wall_axes`, `split_axes`, and `wall_network`, which are derived from prior steps. The process score (1.0) and `task_success` (true) validate that these dependencies are met, but no evidence directly tests alternative pathways (e.g., bypassing wall axes).  

**Trajectory ID:** R01  
**Observations:** All steps completed without failure, and the final publication was accepted.
