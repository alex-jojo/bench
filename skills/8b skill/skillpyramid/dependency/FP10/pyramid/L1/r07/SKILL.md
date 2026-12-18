---
name: dependency-fp10-r07
description: |
  Skill: Resolving Door Positions Requires Explicit Tool Invocation with Reused Extrusion Workflow
---

### Skill: Resolving Door Positions Requires Explicit Tool Invocation  
**Purpose**  
Ensures `door_positions` is generated explicitly through `resolve_door_positions`, with prerequisite wall processing via reused `extrude_and_cut` workflow.

**When to Use**  
After wall footprints are established and wall extrusion/cutting sequence is completed. Required when `door_positions` is the target output and `walls_with_openings` must exist as a prerequisite.

**Inputs / Expected Context**  
- `wall_footprints` (from `build_wall_footprints`)  
- [reuse skill: extrude_and_cut | when: wall_solids and walls_with_openings are prerequisites | provides: validated wall structure for door positioning]  
- `assembled_plan` (from `stitch_sheets`)  
- `metric_mosaic` (from `calibrate_mosaic`)  
- `wall_axes` (from `extract_wall_axes`)  

**Workflow**  
1. **Reuse Extrusion Workflow**: Leverage `extrude_and_cut` to generate `wall_solids` and `walls_with_openings` from `wall_footprints`.  
2. **Resolve Door Positions**: Explicitly invoke `resolve_door_positions` with `assembled_plan`, `metric_mosaic`, and `wall_axes` to produce `door_positions`.  

**Verification**  
Confirm `walls_with_openings` is generated via `extrude_and_cut`, and `door_positions` is produced via `resolve_door_positions`. Ensure `door_positions` appears in `available_outputs` before submission.

**Constraints / Guardrails**  
- **Mandatory Order**: `extrude_and_cut` must precede `resolve_door_positions`.  
- **Dependency Chain**: `extrude_and_cut` is required for `walls_with_openings` to exist.  
- **No Redundancy**: Does not include unnecessary steps like `split_intersections` or `weld_endpoints`.  
- **Tool Enforcement**: `resolve_door_positions` must be called explicitly; no implicit derivation allowed.  

**Output**  
- `door_positions` (from `resolve_door_positions`)
