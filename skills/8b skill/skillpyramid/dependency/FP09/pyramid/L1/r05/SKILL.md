---
name: dependency-fp09-r05
description: |
  Provisional Skill: Wall Openings Workflow with Network Preparation
---

### Provisional Skill: Wall Openings Workflow with Network Preparation  
**Purpose**  
Generate `walls_with_openings` by first creating wall footprints and network, then delegating to the canonical wall openings workflow.  

**When to Use**  
- Required when `walls_with_openings` is the target deliverable.  
- Valid when `wall_network` (from prior wall processing) and `door_positions` (from `resolve_door_positions`) are available.  

**Inputs / Expected Context**  
- `wall_footprints` (from prior wall footprint generation)  
- Available work units for two processing steps (network preparation and openings workflow).  

**Workflow**  
1. **Build Wall Footprints**: Use `build_wall_footprints` to generate initial wall footprints.  
2. **[reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]**  
   - This delegates to the canonical workflow for extrusion, door positioning, and opening cuts.  

**Verification**  
- Confirm `walls_with_openings` appears in `available_outputs` after the delegated workflow completes.  
- Ensure `wall_network` is available before invoking the merged skill.  

**Constraints / Guardrails**  
- Requires `wall_footprints` as a foundational input.  
- Cannot reuse `walls_with_openings` if already produced in the inventory.  
- Work units must cover two processing steps (network preparation and openings workflow).  

**Output**  
- `walls_with_openings` as the final deliverable for publication.
