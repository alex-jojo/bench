---
name: dependency-fp09-r07
description: |
  Resolves Door Positions via Wall Openings Workflow
---

### Skill: Resolves Door Positions via Wall Openings Workflow  

**Purpose**  
Generate `door_positions` by integrating with the wall-openings-workflow, which ensures proper wall extrusion and opening cuts.  

**When to Use**  
- Required when `door_positions` is needed for subsequent operations like `cut_openings`.  
- Valid when `wall_network` (from prior wall processing) is available.  

**Inputs / Expected Context**  
- `wall_network` (from wall processing steps)  
- Available work units for three processing steps (extrusion, positioning, cutting).  

**Workflow**  
1. **Trigger Wall Openings Workflow**:  
   [reuse skill: wall-openings-workflow | when: `wall_network` available | provides: `walls_with_openings`]  
   - This delegates to the merged workflow, which handles `extrude_walls`, `resolve_door_positions`, and `cut_openings` in sequence.  
2. **Verify Output**: Confirm `door_positions` is produced as part of the workflow’s `walls_with_openings` deliverable.  

**Verification**  
- Check that `door_positions` appears in `available_outputs` after the workflow completes.  
- Ensure no missing prerequisites (e.g., `wall_network` before workflow initiation).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover three processing steps (extrusion, positioning, cutting).  

**Output**  
- `door_positions` as a byproduct of the wall-openings-workflow’s `walls_with_openings` deliverable.
