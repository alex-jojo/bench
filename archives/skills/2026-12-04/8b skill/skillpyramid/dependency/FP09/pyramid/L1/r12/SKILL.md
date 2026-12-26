---
name: dependency-fp09-r12
description: |
  Resolves door positions using wall network integration with reusable workflow
---

### Skill: Door Position Resolution via Wall Network Integration  
**Purpose**  
Resolve door positions using a pre-established wall network, leveraging a standardized workflow for consistency and efficiency.  

**When to Use**  
- Required when `door_positions` is needed for subsequent operations.  
- Valid when `wall_network` (from prior wall processing) is available.  

**Inputs / Expected Context**  
- `wall_network` (from `extract_wall_axes`, `split_intersections`, and `weld_endpoints`)  
- Available work units for three processing steps.  

**Workflow**  
1. **Reuse Wall Openings Workflow**:  
   [reuse skill: wall-openings-workflow | when: wall_network exists | provides: door_positions]  
   - This step assumes the wall network is already prepared and delegates to the merged workflow for extrusion, positioning, and cutting.  

**Verification**  
- Confirm `door_positions` appears in `available_outputs` after the workflow completes.  
- Ensure no missing prerequisites (e.g., `wall_network` before workflow execution).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `door_positions` if already produced in the inventory.  
- Work units must cover the three steps in the merged workflow.  

**Output**  
- `door_positions` as the final deliverable for publication.
