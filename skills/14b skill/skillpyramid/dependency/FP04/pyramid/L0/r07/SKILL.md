---
name: dependency-fp04-r07
description: |
  Provisional Skill for Room Floor Delivery (Instance FP04)
---

### Provisional Skill for Room Floor Delivery (Instance FP04)

**Supported Rule:**  
To deliver floor slabs for enclosed rooms (`floor_slabs`), the `build_floor_slabs` operation must be executed **after** generating `wall_solids` via `extrude_walls`. This step is required to satisfy the publication condition for the target deliverable.

**Applicability:**  
- Observed in trajectory **R07**: The attempt to publish failed because `floor_slabs` were not present in the inventory. The trajectory included `extrude_walls` (producing `wall_solids`) but omitted `build_floor_slabs`, which is the direct predecessor of `floor_slabs`.  
- The starting inventory included `assembled_plan` and `metric_mosaic`, but these alone are insufficient for floor slab generation without `wall_solids` and the explicit `build_floor_slabs` step.

**Unresolved Cases:**  
- **Untested Possibility:** Could `build_floor_slabs` be bypassed if `floor_slabs` are already in the starting_stock? (Not ruled out by this evidence.)  
- **Evidence-Ruled-Out Possibility:** Publishing without `floor_slabs` in the inventory is invalid, as shown by the rejected publication in R07.

**Action Dependency Chain:**  
`assembled_plan` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `build_floor_slabs` → `publish`.  

**Note:** A single failure (R07) does not confirm that `build_floor_slabs` is universally required, but it is necessary in this case to meet the deliverable's publication criteria. Alternative paths (e.g., reusing pre-existing `floor_slabs`) remain untested.
