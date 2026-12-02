---
name: dependency-fp11-r07
description: |
  Provisional Skill: Floor Slab Construction Dependency
---

### Provisional Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs (`floor_slabs`), the workflow must first calibrate both fragments (`east_metric`, `west_metric`), stitch sheets into an assembled plan (`assembled_plan`), and extract wall axes (`wall_axes`). These steps establish the spatial framework required for floor slab generation.  

**Applicability**: This rule applies when the target deliverable is `floor_slabs` and the starting stock includes `source_sheets` and one calibrated fragment (`west_metric`). The trajectory demonstrates that missing `floor_slabs` directly caused publication rejection, confirming the dependency.  

**Unresolved Case**: The trajectory does not include `build_floor_slabs` or related steps (e.g., `trace_rooms`, `extrude_walls`). While the evidence rules out publishing without `floor_slabs`, it does not confirm whether additional steps (e.g., resolving door positions or welding endpoints) are strictly required before slab construction.  

**Citation**: Trajectory `R07` (FP11) shows `publish` failed due to absence of `floor_slabs`, establishing that this output is mandatory for submission. The sequence of calibrated sheets and wall axes extraction suggests a partial workflow, but the missing slab-building step invalidates completion.  

**Alternative Explanation**: The failure could also stem from insufficient resources (e.g., work units) or unaccounted processing steps, but the explicit absence of `floor_slabs` in the inventory directly links to the rejection.
