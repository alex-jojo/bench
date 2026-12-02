---
name: dependency-fp09-r13
description: |
  Skill: Floor Slab Construction Dependency with Wall Openings Workflow
---

### Skill: Floor Slab Construction Dependency with Wall Openings Workflow  
**Purpose**  
Generate `floor_slabs` by first establishing wall openings and then constructing slabs based on resolved wall and door configurations.  

**When to Use**  
- Required when `floor_slabs` is the target deliverable.  
- Valid when `assembled_plan` and `wall_network` are available, and wall openings need to be processed before slab construction.  

**Inputs / Expected Context**  
- `assembled_plan` (from prior plan registration)  
- `wall_network` (from wall processing steps)  
- Available work units for wall openings workflow and slab construction.  

**Workflow**  
1. **Process Wall Openings**: [reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]  
   - This step handles extrusion, door positioning, and cutting to prepare walls for slab construction.  
2. **Build Floor Slabs**: Execute `build_floor_slabs` on `wall_network` to generate `floor_slabs`.  

**Verification**  
- Confirm `floor_slabs` appears in `available_outputs` after slab construction.  
- Ensure `walls_with_openings` is produced by the reused workflow before slab generation.  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input for both wall processing and slab generation.  
- Cannot reuse `floor_slabs` if already produced in the inventory.  
- Work units must cover wall openings workflow and slab construction steps.  

**Output**  
- `floor_slabs` as the final deliverable for publication.
