---
name: dependency-fp09-r06
description: |
  Generate floor slabs using calibrated drawings and wall network preparation
---

### Skill: Floor Slabs Workflow  
**Purpose**  
Produce `floor_slabs` by calibrating fragmented drawings, stitching them into a unified plan, extracting wall axes, and building floor slabs from room boundaries.  

**When to Use**  
- Required when `floor_slabs` is the target deliverable.  
- Valid when `east_metric` and `west_metric` are available for calibration.  

**Inputs / Expected Context**  
- `east_metric` and `west_metric` (from calibration)  
- Available work units for four processing steps.  

**Workflow**  
1. **Calibrate Sheets**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare metric fragments.  
2. **Stitch Sheets**: Apply `stitch_sheets` to register the fragments into an assembled plan.  
3. **Extract Wall Axes**: Execute `extract_wall_axes` to define wall structure lines.  
4. **[Reuse] Wall Openings Workflow**:  
   ```text
   [reuse skill: wall-openings-workflow | when: wall_network is available | provides: walls_with_openings]
   ```  
5. **Build Floor Slabs**: Use `build_floor_slabs` on room boundaries to generate final slabs.  

**Verification**  
- Confirm `floor_slabs` appears in `available_outputs` after all steps.  
- Ensure `walls_with_openings` (from reused workflow) is available for slab construction.  

**Constraints / Guardrails**  
- Requires `east_metric` and `west_metric` as foundational inputs.  
- Cannot reuse `floor_slabs` if already produced in the inventory.  
- Work units must cover four processing steps (calibration, stitching, wall axes, slab generation).  

**Output**  
- `floor_slabs` as the final deliverable for publication.
