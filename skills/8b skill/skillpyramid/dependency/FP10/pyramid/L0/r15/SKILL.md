---
name: dependency-fp10-r15
description: |
  Skill: Floor Slab Construction Dependency
---

### Skill: Floor Slab Construction Dependency  
**Supported Rule**: To deliver floor slabs, **trace_rooms** must be executed first to generate **room_boundaries**, which are prerequisites for **build_floor_slabs**.  
**Applicability**: Valid when the required output is **floor_slabs** and the starting inventory includes **assembled_plan**, **door_positions**, **metric_mosaic**, **split_axes**, **wall_axes**, **wall_network**, or **source_sheets**.  
**Unresolved Case**: The trajectory failed because **build_floor_slabs** was omitted, proving that its absence invalidates the deliverable. However, the necessity of intermediate wall operations (e.g., **extrude_walls**) remains untested in this context.  
**Observations**:  
- Trajectory R15’s failure (publication_rejected) confirms that **floor_slabs** was missing, despite completing **trace_rooms** (step 1).  
- **build_floor_slabs** was never called, even though **room_boundaries** (produced by **trace_rooms**) was available.  
**Alternative Explanation**: The workflow might require wall solids or footprints to align floor slabs with structural elements, but this was not tested in the provided instance.
