---
name: dependency-fp10-r03
description: |
  Provisional Skill: Sequence Rule for Floor Slab Construction with Reused Wall Operations
---

### Provisional Skill: Sequence Rule for Floor Slab Construction with Reused Wall Operations  
**Purpose**  
Produce `floor_slabs` by first establishing a wall network through axis splitting and endpoint welding, then tracing rooms, and finally building slabs. Integrates wall extrusion and opening cuts via a reusable skill.  

**When to Use**  
When `floor_slabs` is required and the inventory includes `assembled_plan`, `metric_mosaic`, `source_sheets`, and `wall_axes`. Requires splitting axes and welding endpoints to derive `wall_network` before room tracing.  

**Inputs / Expected Context**  
- `assembled_plan`  
- `metric_mosaic`  
- `source_sheets`  
- `wall_axes`  

**Workflow**  
1. **Split Intersections**: Use `split_intersections` to prepare wall axes for network formation.  
2. **Weld Endpoints**: Apply `weld_endpoints` to create a coherent wall network (`wall_network`).  
3. **Trace Rooms**: Execute `trace_rooms` to identify room boundaries (`room_boundaries`).  
4. **Reuse Wall Operations**: [reuse skill: extrude_and_cut | when: walls_with_openings needed | provides: walls_with_openings]  
5. **Build Floor Slabs**: Use `build_floor_slabs` with traced room boundaries to generate `floor_slabs`.  

**Verification**  
Confirm `wall_network` is generated from `split_intersections` and `weld_endpoints`, `room_boundaries` from `trace_rooms`, and `floor_slabs` from `build_floor_slabs`. Ensure `walls_with_openings` is produced via `extrude_and_cut` before slab construction.  

**Constraints / Guardrails**  
- **Mandatory Order**: Splitting, welding, and tracing must precede wall operations and slab building.  
- **Dependency Chain**: `extrude_and_cut` requires `wall_footprints` and `door_positions` from prior steps.  
- **No Redundancy**: Excludes steps like `split_intersections` or `weld_endpoints` in the reused skill.  
- **Inventory Check**: Skips splitting/welding if `wall_network` is already present.  

**Output**  
- `wall_network` (from `split_intersections` and `weld_endpoints`)  
- `room_boundaries` (from `trace_rooms`)  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (from `extrude_and_cut`)
