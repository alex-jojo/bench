---
name: dependency-fp05-r19
description: |
  Provisional Skill: Wall and Floor Completion Dependency
---

### Provisional Skill: Wall and Floor Completion Dependency  
**Purpose**  
Achieve a valid `complete_model` by sequentially calibrating fragments, stitching sheets, constructing a wall network, and completing structural elements.  

**When to Use**  
This skill is required when the inventory includes `source_sheets` and one calibrated fragment (`west_metric`). It ensures wall network formation and downstream operations for door positioning, openings, and floor slabs.  

**Inputs / Expected Context**  
- `source_sheets` (unstitched fragments)  
- `west_metric` (calibrated west fragment)  
- `assembled_plan` (from `stitch_sheets`)  

**Workflow**  
1. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Stitch Sheets**: Use `stitch_sheets` to combine fragments into `assembled_plan`.  
3. **Construct Wall Network**:  
   [reuse skill: construct-wall-network | when: wall network needed | provides: wall_network]  
4. **Extrude Walls**: Apply `extrude_walls` to create wall solids.  
5. **Resolve Doors**: Use `resolve_door_positions` to determine opening locations.  
6. **Cut Openings**: Execute `cut_openings` based on resolved door positions.  
7. **Build Floors**: Run `build_floor_slabs` to finalize floor structures.  

**Verification**  
Confirm the presence of `wall_network`, `wall_solids`, and `floor_slabs` in the inventory. This sequence ensures publication readiness by fulfilling all structural dependencies.  

**Constraints / Guardrails**  
- Requires `assembled_plan` as a prerequisite for wall network construction.  
- Cannot reuse completed steps (e.g., `stitch_sheets` or `extrude_walls` cannot be rerun).  
- Fails if `assembled_plan` or `wall_network` is missing.  

**Output**  
- `wall_network`: Resolved wall framework for downstream operations.  
- `wall_solids`: Extruded walls ready for openings.  
- `floor_slabs`: Completed floor structures for final publication.
