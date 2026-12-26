---
name: dependency-fp06-r01
description: |
  Resolve door positions using wall network integration with reusable preparation sequence
---

### Provisional Skill: Door Position Resolution via Wall Network Integration  
**Purpose**  
Resolve door positions using a reusable wall preparation sequence and publish the results when all prerequisites are met.  

**When to Use**  
When the target requires door-position tables and the inventory includes `assembled_plan`, `metric_mosaic`, and the outputs from the wall preparation sequence.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- Outputs from `wall-preparation-sequence` (implicit through reuse)  

**Workflow**  
1. **Calibrate Mosaic**: Execute `calibrate_mosaic` to produce `metric_mosaic` for alignment.  
2. **Reuse Wall Preparation**: [reuse skill: wall-preparation-sequence | when: `assembled_plan` and `metric_mosaic` are available | provides: `door_positions`, `walls_with_openings`, and `wall_network"]  
3. **Publish**: Call `publish` once `door_positions` and all intermediate outputs are confirmed in inventory.  

**Verification**  
Confirm `door_positions` and `walls_with_openings` are present in inventory after execution.  

**Constraints / Guardrails**  
- Must execute `calibrate_mosaic` first to ensure metric alignment.  
- Cannot repeat steps after completion due to single-use processing rules.  
- Relies on `wall-preparation-sequence` to handle axis extraction, welding, and opening resolution.  

**Output**  
- `door_positions`  
- `walls_with_openings`  
- `wall_network`
