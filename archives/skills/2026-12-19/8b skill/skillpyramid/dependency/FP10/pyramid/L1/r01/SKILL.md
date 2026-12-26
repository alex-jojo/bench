---
name: dependency-fp10-r01
description: |
  Resolve door positions using wall network integration with extrusion and cutting sequence
---

### Skill: Door Position Resolution via Wall Network Integration

**Purpose**  
Resolve `door_positions` by integrating wall network data, leveraging a reusable extrusion and cutting sequence to ensure geometric consistency.

**When to Use**  
After wall footprints are established and door positions are resolved. Required when `door_positions` is the target output and `wall_network` must exist as a prerequisite.

**Inputs / Expected Context**  
- `assembled_plan` (from `stitch_sheets`)  
- `source_sheets` (from `calibrate_east_sheet`/`calibrate_west_sheet`)  
- `wall_footprints` (from `build_wall_footprints`)  
- `door_positions` (from `resolve_door_positions`)  

**Workflow**  
1. **[reuse skill: extrude_and_cut | when: wall_footprints and door_positions are available | provides: wall_solids and walls_with_openings]**  
   Reuse the extrusion and cutting sequence to generate wall solids and openings.  
2. **Calibrate Assembled Plan**: Apply `calibrate_mosaic` to `assembled_plan` for metric alignment.  
3. **Extract Wall Axes**: Use `extract_wall_axes` to define wall structural lines.  
4. **Split Axes**: Execute `split_intersections` to divide axes at junctions.  
5. **Weld Endpoints**: Run `weld_endpoints` to form a cohesive wall network.  
6. **Resolve Door Positions**: Finalize `door_positions` using the integrated wall network.  

**Verification**  
Confirm `wall_solids` and `walls_with_openings` are generated via `extrude_and_cut`, and `door_positions` appears in `available_outputs` after wall network completion.

**Constraints / Guardrails**  
- **Mandatory Order**: `extrude_and_cut` must precede wall network operations.  
- **Dependency Chain**: `resolve_door_positions` is required for `cut_openings` in `extrude_and_cut`.  
- **No Redundancy**: Excludes non-essential steps like `split_intersections` unless explicitly needed.  

**Output**  
- `door_positions` (final deliverable)  
- `wall_network` (intermediate for geometric consistency)
