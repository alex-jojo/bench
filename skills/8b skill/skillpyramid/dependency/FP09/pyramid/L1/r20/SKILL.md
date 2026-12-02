---
name: dependency-fp09-r20
description: |
  Skill to generate floor slabs through wall network preparation, wall openings workflow, and room boundary tracing
---

### Skill: Floor Slabs Workflow  
**Purpose**  
Produce `floor_slabs` by first establishing a wall network, generating walls_with_openings through shared workflow, and then tracing room boundaries to create slabs.  

**When to Use**  
- Required when `floor_slabs` is the target deliverable.  
- Valid when `wall_network` (from prior wall processing) is available.  

**Inputs / Expected Context**  
- `wall_network` (from prior wall processing)  
- Available work units for three processing steps: network preparation, wall openings workflow, and slab generation.  

**Workflow**  
1. **Prepare Wall Network**: Use `weld_endpoints` to join wall segments into a cohesive network.  
2. **Wall Openings Workflow**: [reuse skill: wall-openings-workflow | when: wall_solids are required | provides: walls_with_openings]  
3. **Trace Room Boundaries**: Apply `trace_rooms` to identify enclosed spaces from the wall network.  
4. **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` to create `floor_slabs`.  

**Verification**  
- Confirm `floor_slabs` appears in `available_outputs` after all steps.  
- Ensure no missing prerequisites (e.g., `wall_network` before `trace_rooms`).  

**Constraints / Guardrails**  
- Requires `wall_network` as a foundational input.  
- Cannot reuse `floor_slabs` if already produced in the inventory.  
- Work units must cover three processing steps (network preparation, wall openings, slab generation).  

**Output**  
- `floor_slabs` as the final deliverable for publication.
