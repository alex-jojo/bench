---
name: dependency-fp09-r15
description: |
  Skill: Door Position Resolution Dependency
---

### Skill: Door Position Resolution Dependency  
**Purpose**  
Ensure `resolve_door_positions` is executed before submission by delegating to the canonical wall openings workflow.  

**When to Use**  
- Required when `door_positions` is absent from the inventory at submission.  
- Valid when `wall_solids` (from `extrude_walls`) are available.  

**Inputs / Expected Context**  
- `wall_solids` (from prior wall extrusion)  
- Available work units for three processing steps.  

**Workflow**  
1. **Delegate to Wall Openings Workflow**:  
   [reuse skill: wall-openings-workflow | when: wall_solids available | provides: door_positions]  
   - This ensures `resolve_door_positions` is executed as part of the canonical sequence.  

**Verification**  
- Confirm `door_positions` appears in `available_outputs` after the workflow completes.  
- Ensure `wall_solids` are present before invoking the workflow.  

**Constraints / Guardrails**  
- Requires `wall_solids` as a foundational input.  
- Cannot reuse `door_positions` if already produced in the inventory.  
- Work units must cover three processing steps (extrusion, positioning, cutting).  

**Output**  
- `door_positions` as a prerequisite for subsequent workflows.
