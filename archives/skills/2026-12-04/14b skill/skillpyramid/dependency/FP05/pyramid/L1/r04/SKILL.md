---
name: dependency-fp05-r04
description: |
  Provisional Skill: Wall Model Preparation with Reused Wall Network
---

### Provisional Skill: Wall Model Preparation with Reused Wall Network

**Supported Rules:**
- To deliver `walls_with_openings`, **`cut_openings`** must be executed **after** `extrude_walls` (to generate `wall_solids`) and **after** `resolve_door_positions` (to locate openings in model coordinates).  
- **`resolve_door_positions`** is required to provide input for `cut_openings`.  
- **`extrude_walls`** must be performed before `cut_openings` to generate the wall solids that openings are cut into.  

**Applicability:**  
This applies to work orders targeting `walls_with_openings` when `wall_footprints` (not `wall_solids`) are in the starting inventory. The trajectory `R04` confirms that omitting `extrude_walls` prevents `cut_openings` from being triggered, leading to publication failure.  

**Unresolved Cases:**  
- Whether `build_floor_slabs` is necessary for `walls_with_openings` (trajectory `R04` included it but the deliverable failed; no evidence confirms its relevance).  
- Alternative paths using `wall_network` or `room_boundaries` to infer wall geometry (not tested here).  

**Observations from R04:**  
- `resolve_door_positions` (step 1) and `trace_rooms` (step 2) were executed but did not contribute to `walls_with_openings`.  
- `build_floor_slabs` (step 3) added `floor_slabs` but did not enable publication.  
- `publish` failed because `walls_with_openings` was not in the inventory.  

**Untested Possibility:**  
- If `extrude_walls` were executed before `build_floor_slabs`, would `cut_openings` then succeed? (Not ruled out by evidence.)  

**Evidence-Ruled-Out Possibility:**  
- `publish` can succeed without `walls_with_openings` (trajectory `R04` attempted this but failed).  

**Reused Capability:**  
[reuse skill: wall-network-preparation | when: wall network required | provides: connected wall geometry]

**Workflow Adjustments:**  
- The wall network preparation sequence (stitch_sheets → extract_wall_axes → split_intersections → weld_endpoints) is now delegated to the shared `wall-network-preparation` skill. This ensures consistent wall geometry generation across multiple skills.  

**Critical Path for `walls_with_openings`:**  
1. Reuse `wall-network-preparation` to generate `wall_network` (if applicable to context)  
2. Execute `extrude_walls` to generate `wall_solids`  
3. Resolve door positions with `resolve_door_positions`  
4. Cut openings in `wall_solids` using `cut_openings`  
5. Confirm `walls_with_openings` is present in available_outputs before attempting publication  

**Constraints / Guardrails:**  
- Must be executed before any wall-dependent operations (door positioning, extrusion, etc.)  
- Cannot be rerun after completion (single-use processing)  
- Requires valid `assembled_plan` with aligned fragments if wall-network-preparation is used  
- `extrude_walls` must be executed before `cut_openings` regardless of wall network status  

**Output:**  
`walls_with_openings` (wall solids with scheduled openings ready for publication)
