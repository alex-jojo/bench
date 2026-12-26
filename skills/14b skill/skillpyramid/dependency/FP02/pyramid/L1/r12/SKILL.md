---
name: dependency-fp02-r12
description: |
  Provisional Skill: **Construct Complete Floor-Plan Model**
---

### Provisional Skill: **Construct Complete Floor-Plan Model**

**Supported Rules:**  
- To deliver `complete_model` (room floors + walls with door openings), **build_floor_slabs** and **cut_openings** are required.  
- **extrude_walls** must precede **cut_openings** to generate wall solids for openings.  
- **resolve_door_positions** is necessary to locate openings in model coordinates before cutting.  
- **trace_rooms** and **build_wall_footprints** are needed to define room boundaries and wall footprints.  

**Applicability:**  
- Starting from `assembled_plan`, `wall_network`, and `split_axes` (already in `starting_stock`), the trajectory confirms that **build_wall_footprints** → [reuse generate-walls-with-openings] → **trace_rooms** → **build_floor_slabs** → **publish** is a valid sequence.  
- **calibrate_east_sheet**, **calibrate_west_sheet**, and **stitch_sheets** were not required, as `assembled_plan` and `metric_mosaic` were already present.  

**Unresolved Cases:**  
- No evidence rules out alternative sequences (e.g., reordering **trace_rooms** or **build_floor_slabs**).  
- Unclear if **weld_endpoints** or **split_intersections** could be omitted if `wall_network` and `split_axes` are already provided.  

**Observations from Trajectory R12:**  
- All required outputs (`walls_with_openings`, `floor_slabs`, `room_boundaries`) were confirmed in `available_outputs` before **publish**.  
- **process_score** incremented with each critical step, confirming their necessity for `complete_model`.  

**Note:** This skill applies only to instances where `assembled_plan`, `wall_network`, and `split_axes` are pre-existing. Repeating steps or recalibrating sheets would void the candidate.

[reuse skill: generate-walls-with-openings | when: wall_footprints available | provides: walls_with_openings]
