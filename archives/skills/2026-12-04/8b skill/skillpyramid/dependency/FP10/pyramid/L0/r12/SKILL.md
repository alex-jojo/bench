---
name: dependency-fp10-r12
description: |
  Provisional Skill: Sequential Processing for Wall Openings
---

### Provisional Skill: Sequential Processing for Wall Openings  
**Supported Rule:** To deliver *walls_with_openings*, the sequence **trace_rooms → build_wall_footprints → extrude_walls → cut_openings → publish** is valid under the recorded conditions. This chain leverages starting_stock artifacts like *assembled_plan*, *door_positions*, *wall_network*, and *wall_axes* to produce the required output.  

**Observations:**  
- **Step 1 (trace_rooms):** Produces *room_boundaries*, confirming room identification is prerequisite to wall modeling.  
- **Step 2 (build_wall_footprints):** Requires *wall_network* (from starting_stock) to generate *wall_footprints*, establishing dependency on prior wall connectivity.  
- **Step 3 (extrude_walls):** Uses *wall_footprints* to create *wall_solids*, linking 2D footprints to 3D solids.  
- **Step 4 (cut_openings):** Depends on *door_positions* (from starting_stock) and *wall_solids* to produce *walls_with_openings*, validating that openings are resolved after wall extrusion.  
- **Step 5 (publish):** Completes the order once all artifacts are available.  

**Unresolved Cases:**  
- Alternative sequences (e.g., using *split_axes* before *trace_rooms*) are untested but not ruled out.  
- The role of *metric_mosaic* and *source_sheets* in this trajectory remains unspecified.  

**Caveat:** This sequence works for FP10-R12 but does not guarantee success in all instances (e.g., cases with missing *wall_network* or altered dependencies).
