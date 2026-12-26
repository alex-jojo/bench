---
name: dependency-fp02-r02
description: |
  Provisional Skill: **Floor Slabs Construction as a Required Final Step**
---

### Provisional Skill: **Floor Slabs Construction as a Required Final Step**

**Supported Rules:**  
1. **Mandatory Step:** The `build_floor_slabs` tool is required to produce the deliverable `floor_slabs`, which is explicitly listed as the target output in the work order.  
2. **Dependency Order:** `build_floor_slabs` must be executed **after** `trace_rooms` (which produces `room_boundaries`) to ensure room boundaries are defined before slab construction.  
3. **Publication Condition:** The `publish` tool can only be used when `floor_slabs` is present in the inventory.  

**Applicability:**  
This rule applies to work orders requiring `floor_slabs` as the final deliverable, where the starting stock includes `assembled_plan`, `metric_mosaic`, and `source_sheets` (as in this instance).  

**Unresolved Cases:**  
- **Untested Possibility:** Could `floor_slabs` be generated implicitly via another tool (e.g., `extrude_walls`)? The evidence rules this out, as `extrude_walls` produces `wall_solids`, not slabs.  
- **Alternative Explanation:** If `room_boundaries` are already defined (via `trace_rooms`), could `floor_slabs` be inferred without explicit construction? The rejection of the final `publish` action in this case confirms that explicit `build_floor_slabs` is necessary.  

**Observations from Trajectory R02:**  
- The trajectory omitted `build_floor_slabs`, resulting in its absence from the final inventory.  
- The `publish` step failed due to missing `floor_slabs`, confirming its critical role.  
- Earlier steps (e.g., `trace_rooms`, `cut_openings`) were completed but did not substitute for slab construction.  

**Caveats:**  
This rule is derived from a single failed episode and cannot establish an "always" requirement. Other workflows might prioritize alternative paths (e.g., using `wall_solids` for slabs), but the evidence here invalidates such possibilities.
