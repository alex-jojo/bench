---
name: dependency-fp11-r07
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Sequence of Calibration and Assembly Precedes Floor Slab Construction**  
- **Supported Rule**: Calibration of fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) and stitching sheets (`stitch_sheets`) are prerequisites for extracting wall axes (`extract_wall_axes`), which is a prerequisite for generating floor slabs (`build_floor_slabs`).  
- **Observations**:  
  - In trajectory R07, `calibrate_east_sheet` and `stitch_sheets` were executed, producing `east_metric`, `assembled_plan`, and `wall_axes`. However, `build_floor_slabs` was never invoked, leading to the rejection of the final `publish` step.  
  - The absence of `floor_slabs` in the final inventory confirms that the required output was not generated, despite completing earlier steps.  
- **Untested Possibility**:  
  - Whether `extrude_walls` or `resolve_door_positions` must precede `build_floor_slabs` remains unverified. The trajectory does not include these steps, so their necessity cannot be confirmed.  
- **Ruled Out Case**:  
  - The `publish` step cannot succeed without `floor_slabs`, as demonstrated by the rejection in R07. This establishes that `floor_slabs` is a mandatory output for the deliverable.  
- **Alternative Explanations**:  
  - The failure could stem from missing steps (e.g., `extrude_walls`), resource constraints, or incorrect ordering of operations. However, the trajectory’s incomplete sequence does not confirm or deny these possibilities.  

**Applicability**: This skill applies to workflows requiring calibration, assembly, and wall-axis extraction before floor slab generation. It does not generalize to cases where additional steps (e.g., door positioning) are required.
