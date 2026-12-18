---
name: dependency-fp10-r11
description: |
  Skill: Floor Slab Construction Sequence with Wall Preparation
---

### Skill: Floor Slab Construction Sequence with Wall Preparation  
**Purpose**  
Constructs `floor_slabs` by first preparing walls through extrusion and opening cuts, then welding endpoints, tracing rooms, and building floor slabs.

**When to Use**  
After wall footprints are established, door positions are resolved, and wall preparation is complete. Required when `floor_slabs` is the target output and wall solids with openings are needed as a prerequisite.

**Inputs / Expected Context**  
- `wall_footprints` (from `build_wall_footprints`)  
- `door_positions` (from `resolve_door_positions`)  
- `assembled_plan`, `metric_mosaic`, `source_sheets`, `split_axes`, `wall_axes` (from starting_stock)  

**Workflow**  
1. **Prepare Walls**: [reuse skill: extrude_and_cut | when: wall_footprints and door_positions are available | provides: walls_with_openings]  
2. **Weld Endpoints**: Apply `weld_endpoints` to create `wall_network` from `wall_footprints`.  
3. **Trace Rooms**: Use `trace_rooms` with `wall_network` to generate `room_boundaries`.  
4. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`.  

**Verification**  
Confirm `walls_with_openings` is generated from `extrude_and_cut`, `wall_network` is created from `weld_endpoints`, `room_boundaries` is derived from `trace_rooms`, and `floor_slabs` is produced via `build_floor_slabs`. Ensure all outputs appear in `available_outputs` before submission.

**Constraints / Guardrails**  
- **Mandatory Order**: `extrude_and_cut` must precede `weld_endpoints`.  
- **Dependency Chain**: `resolve_door_positions` and `build_wall_footprints` are required for `extrude_and_cut` to function.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `extract_wall_axes`.  
- **Prerequisite Check**: Fails if `wall_footprints` or `door_positions` are missing.  

**Output**  
- `floor_slabs` (from `build_floor_slabs`)  
- `walls_with_openings` (from `extrude_and_cut`)  
- `wall_network` (from `weld_endpoints`)  
- `room_boundaries` (from `trace_rooms`)
