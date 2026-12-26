---
name: extrude-walls-before-cut-openings
description: |
  Ensures wall solids are generated before cutting openings, with door position resolution as a prerequisite
---

### Skill: Wall Extrusion and Opening Cuts Sequence
**Purpose**  
Guarantees wall solids are extruded before openings are cut, with door positions resolved to ensure accurate openings.

**When to Use**  
After wall network is established and before cutting openings. Required when `walls_with_openings` is the target output and `wall_solids` must exist as a prerequisite.

**Inputs / Expected Context**  
- `wall_network` (from stitching or axis processing)  
- `split_axes` (for alignment)  
- `assembled_plan` (for coordinate reference)  

**Workflow**  
1. **Extrude Walls**: Apply `extrude_walls` to generate `wall_solids` from existing wall network/footprints.  
2. **[reuse skill: extrude_and_cut | when: wall_solids is needed | provides: wall_solids and walls_with_openings]**  
   - Leverages pre-existing `door_positions` from starting stock to cut openings directly.  
3. **Verify Output**: Confirm `walls_with_openings` appears in `available_outputs` before submission.

**Verification**  
Confirm `wall_solids` is generated from `extrude_walls`, and `walls_with_openings` is produced via the referenced skill. Check that `walls_with_openings` appears in `available_outputs` before submission.

**Constraints / Guardrails**  
- **Mandatory Order**: `extrude_walls` must precede `cut_openings`.  
- **Dependency Chain**: `resolve_door_positions` is required for `cut_openings` to function, but this is handled externally.  
- **Wall Solids Requirement**: Cannot proceed without valid `wall_solids` from `extrude_walls`.  
- **No Redundancy**: Does not include unnecessary steps like `build_wall_footprints` unless explicitly required by starting stock.  

**Output**  
- `wall_solids` (from `extrude_walls`)  
- `walls_with_openings` (from `extrude_and_cut`)
