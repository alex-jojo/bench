---
name: dependency-fp05-r15
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency

**Purpose**  
Ensure "door_positions" is generated via `resolve_door_positions` before publication, leveraging a reusable wall network construction workflow.

**When to Use**  
Required when "door_positions" is needed as a deliverable, with `assembled_plan`, `wall_axes`, or `wall_network` in inventory.

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_axes` (from extracted wall axes)  
- `wall_network` (optional, if already available)  

**Workflow**  
1. [reuse skill: construct-wall-network | when: wall_network is required | provides: wall_network]  
2. **Resolve Door Positions**: Use `resolve_door_positions` to generate `door_positions` from the available inputs.  

**Verification**  
Confirm `door_positions` exists in inventory after `resolve_door_positions` execution. This output is critical for publication.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite.  
- Cannot reuse completed steps (e.g., `split_intersections` or `weld_endpoints` cannot be rerun).  
- Fails if `resolve_door_positions` is not executed before `publish`.  

**Output**  
- `door_positions`: Resolved door positions for downstream operations.
