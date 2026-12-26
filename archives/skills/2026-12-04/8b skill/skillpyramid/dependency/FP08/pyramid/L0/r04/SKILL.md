---
name: dependency-fp08-r04
description: |
  Skill: Wall Openings Require Extrusion Before Cutting
---

### Skill: Wall Openings Require Extrusion Before Cutting  
**Supported Rules:**  
1. **Extrusion Precedes Openings:** To produce `walls_with_openings`, the intermediate output `wall_solids` (from `extrude_walls`) must exist. This is inferred from the absence of `walls_with_openings` in the final inventory and the presence of `wall_network` (a prerequisite for extrusion) in the starting stock.  
2. **Missing Step in Trajectory:** The trajectory (R04) omitted `extrude_walls` and `cut_openings`, directly leading to the failed publication. This rules out the possibility of achieving the target output without these steps.  

**Unresolved Cases:**  
- **Alternative Path:** Could `cut_openings` be applied to non-extruded walls (e.g., `wall_footprints`)? The evidence does not confirm or refute this, as the trajectory did not test it.  
- **Tool Dependencies:** The failure does not rule out the possibility that `resolve_door_positions` or `trace_rooms` could indirectly influence the need for extrusion, but this remains untested.  

**Observations:**  
- The trajectory’s `available_outputs` included `wall_network` but not `wall_solids`, indicating the missing `extrude_walls` step.  
- The rejected publication confirms `walls_with_openings` was absent, validating the necessity of `cut_openings` as a subsequent step.  

**Applicability:** This rule applies to instances where `walls_with_openings` is required, and the starting stock includes `wall_network` or similar precursors.
