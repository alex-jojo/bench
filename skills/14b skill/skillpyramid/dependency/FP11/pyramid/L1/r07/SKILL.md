---
name: dependency-fp11-r07
description: |
  Provisional Skill: Floor Slab Generation Workflow
---

### Provisional Skill: Floor Slab Generation Workflow

**Supported Rules:**
- To generate `floor_slabs`, **[reuse skill: generate-room-boundaries | when: wall network ready | provides: room boundaries]** must first produce `room_boundaries`.
- **`stitch_sheets`** and **`extract_wall_axes`** are prerequisites for room boundary identification but do not directly enable slab creation.
- **`publish`** requires `floor_slabs` in the inventory, which was absent in this case.

**Applicability:**
- This trajectory confirms that calibrating fragments (`calibrate_east_sheet`, `stitch_sheets`) and extracting axes (`extract_wall_axes`) are early steps but insufficient for final delivery. 
- The failure at `publish` (trajectory R07) establishes that `floor_slabs` must be explicitly generated via **`build_floor_slabs`** after room boundaries are defined via the shared processing workflow.

**Unresolved Cases:**
- Whether `generate-room-boundaries` depends on `split_intersections` or `weld_endpoints` (not tested here).
- If `room_boundaries` can be derived from `wall_axes` alone (trajectory R07 did not test this).

**Observations:**
- Trajectory R07: `publish` failed due to missing `floor_slabs`, despite having `assembled_plan`, `wall_axes`, and `source_sheets`.
- The starting_stock included `west_metric` but not `room_boundaries`, which may have been required for `build_floor_slabs`.
