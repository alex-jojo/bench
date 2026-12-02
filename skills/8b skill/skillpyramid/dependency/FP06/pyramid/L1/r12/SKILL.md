---
name: dependency-fp06-r12
description: |
  Provisional Skill: Floor Slab Generation via Room Boundaries with Door Position Dependency
---

### Provisional Skill: Floor Slab Generation via Room Boundaries with Door Position Dependency

**Purpose**  
Generate `floor_slabs` using `room_boundaries` while ensuring prerequisite dependencies for door position resolution are met.

**When to Use**  
When `floor_slabs` are required and `room_boundaries` is not already present in the inventory. Assumes `trace_rooms` is the sole method to generate `room_boundaries`.

**Inputs / Expected Context**  
- `room_boundaries` (produced by `trace_rooms`)  
- `wall_solids` (produced by `extrude_walls`)  
- `assembled_plan` (produced by `stitch_sheets`)  

**Workflow**  
1. [reuse skill: validate-door-prerequisites | when: wall_solids and assembled_plan required | provides: validated dependencies]  
2. Confirm `room_boundaries` exists via `trace_rooms`.  
3. Execute `build_floor_slabs` to generate `floor_slabs`.  
4. Publish `floor_slabs` once available.  

**Verification**  
Check that `floor_slabs` is produced only after `room_boundaries` is confirmed and dependencies for door position resolution are validated.

**Constraints / Guardrails**  
- Fails if `room_boundaries`, `wall_solids`, or `assembled_plan` is missing.  
- Cannot be used independently without prerequisite tools.  

**Output**  
`floor_slabs` with guaranteed dependencies met.
