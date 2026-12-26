---
name: dependency-fp02-r11
description: |
  Provisional Skill: Floor Slab Generation Workflow
---

### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules:**  
- To generate `floor_slabs` for enclosed rooms, the following sequence is required:  
  1. **Extract wall axes** (`extract_wall_axes`) to define structural lines.  
  2. **Split intersections** (`split_intersections`) to resolve axis crossings.  
  3. **Weld endpoints** (`weld_endpoints`) to form continuous wall networks.  
  4. **Trace rooms** (`trace_rooms`) to identify room boundaries from the wall network.  
  5. **Build floor slabs** (`build_floor_slabs`) using the traced room boundaries.  

**Applicability:**  
- This workflow applies when the starting inventory includes `assembled_plan` and `metric_mosaic` (as in trajectory R11).  
- The required output `floor_slabs` depends on `room_boundaries`, which is derived from processing wall axes and networks.  

**Observations from R11:**  
- All steps (extract_wall_axes → split_intersections → weld_endpoints → trace_rooms → build_floor_slabs) were necessary and sufficient to produce `floor_slabs`.  
- Publication (`publish`) succeeded only after `floor_slabs` was confirmed in the inventory.  
- [reuse skill: generate-walls-with-openings | when: wall_solids and door_positions available | provides: walls_with_openings] (removed: not required for floor slab generation)  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `calibrate_east_sheet`/`calibrate_west_sheet` or `extrude_walls` are redundant here (not required for floor slabs).  
- **Ruled Out:** Steps like `cut_openings` or `resolve_door_positions` are unnecessary for this task, as the deliverable does not require wall openings or door placements.  

**Alternative Explanations:**  
- The starting_stock’s `assembled_plan` and `metric_mosaic` may already encode room boundaries, but trajectory R11 confirms that explicit `trace_rooms` processing is still required to derive `room_boundaries`.  
- A single example (R11) does not confirm that this sequence is universally required; other tasks might bypass steps if starting_stock includes precomputed `room_boundaries`.
