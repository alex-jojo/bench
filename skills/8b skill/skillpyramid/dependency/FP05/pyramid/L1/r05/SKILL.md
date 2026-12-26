---
name: dependency-fp05-r05
description: |
  Resolves door positions using calibrated wall networks and axis alignments
---

### Skill: Door Position Resolution  
**Purpose**  
Generate precise `door_positions` by leveraging a calibrated wall network and aligned axes, ensuring accurate opening placement for subsequent construction operations.  

**When to Use**  
This skill is required when resolving door positions as a deliverable, after establishing a coherent wall network and axis alignment framework.  

**Inputs / Expected Context**  
- `assembled_plan` (from stitched sheets)  
- `wall_network` (from wall network construction)  
- `door_openings` (predefined or scheduled openings)  

**Workflow**  
1. **Build Wall Network**: [reuse skill: construct-wall-network | when: wall network prerequisites are met | provides: wall_network]  
2. **Resolve Door Positions**: Execute `resolve_door_positions` on `wall_network` and `door_openings` to generate `door_positions`.  

**Verification**  
Confirm the presence of `door_positions` in the inventory after execution. This output is critical for cutting openings and ensuring structural alignment.  

**Constraints / Guardrails**  
- Requires `assembled_plan` and `door_openings` as prerequisites.  
- Cannot reuse completed steps (e.g., `resolve_door_positions` cannot be rerun).  
- Fails if `wall_network` or `door_openings` are missing.  

**Output**  
- `door_positions`: Precisely located door openings for downstream operations.
