---
name: dependency-fp01-r07
description: |
  Provisional Skill: Door Position Resolution Dependency
---

### Provisional Skill: Door Position Resolution Dependency  
**Supported Rule:** To deliver the required `door_positions`, the sequence **must** include:  
1. Calibrating both fragments (`calibrate_east_sheet`, `calibrate_west_sheet`).  
2. Stitching the sheets into an assembled plan (`stitch_sheets`).  
3. Extracting wall axes (`extract_wall_axes`) and splitting intersections (`split_intersections`).  
4. Extruding walls into solids (`extrude_walls`) and cutting openings (`cut_openings`).  
5. Resolving door positions via `resolve_door_positions`.  

**Applicability:** This rule applies when the target deliverable is `door_positions` and the starting stock includes `source_sheets` and one calibrated fragment (`west_metric`).  

**Unresolved Cases:**  
- The trajectory **R07** failed to execute `calibrate_west_sheet` or `resolve_door_positions`, leading to a rejected publication. This rules out skipping steps 1–5.  
- Alternative paths (e.g., using `metric_mosaic` instead of `assembled_plan`) are untested but could be viable if `calibrate_mosaic` is available.  

**Observation:** The trajectory’s failure confirms that missing steps (e.g., wall extrusion, opening cuts) prevent achieving `door_positions`, even if earlier steps (e.g., axis splitting) are completed.
