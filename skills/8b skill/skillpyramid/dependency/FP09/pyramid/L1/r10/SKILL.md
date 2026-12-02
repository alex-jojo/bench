---
name: dependency-fp09-r10
description: |
  Ensures wall extrusion precedes openings via canonical workflow
---

### Provisional Skill: Wall Openings Require Extrusion Before Cutting  
**Purpose**  
Guarantee `walls_with_openings` is generated through the canonical sequence of wall extrusion, door positioning, and opening cuts.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` (from prior wall processing) is available.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- Available work units for the canonical workflow.  

**Workflow**  
1. [reuse skill: wall-openings-workflow | when: wall_network available | provides: walls_with_openings]  
   - Delegate to the merged workflow for sequential extrusion, door positioning, and cutting.  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after workflow execution.  
- Ensure no missing prerequisites (e.g., `wall_network` before workflow initiation).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover the canonical workflow's processing steps.  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
