---
name: dependency-fp06-r15
description: |
  Skill: Floor Slab Construction Dependency with Door Position Prerequisites
---

### Skill: Floor Slab Construction Dependency  
**Purpose**  
Ensure `floor_slabs` are built using `build_floor_slabs` after validating prerequisite dependencies, including door position resolution.  

**When to Use**  
When `floor_slabs` are required and the inventory lacks them, but `wall_solids` and `door_positions` must be confirmed first.  

**Inputs / Expected Context**  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  
- `door_positions` (produced by `resolve_door_positions`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: door positions required | provides: validated door positions]  
2. Confirm `wall_solids` exists via `extrude_walls`.  
3. Execute `build_floor_slabs` to generate `floor_slabs`.  

**Verification**  
Check that `floor_slabs` is produced only after door positions and wall solids are confirmed.  

**Constraints / Guardrails**  
- Fails if `wall_solids`, `assembled_plan`, or `door_positions` is missing.  
- Cannot be used independently without prerequisite tools.  

**Output**  
`floor_slabs` with guaranteed dependencies met.
