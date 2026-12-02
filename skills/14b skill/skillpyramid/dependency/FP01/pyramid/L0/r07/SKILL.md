---
name: dependency-fp01-r07
description: |
  Provisional Skill: Resolve Door Positions for Scheduled Openings
---

### Provisional Skill: Resolve Door Positions for Scheduled Openings

**Supported Rules:**  
- To produce `door_positions`, the `resolve_door_positions` tool **must be executed** after wall axes or assembled plan data is available.  
- The trajectory confirms that skipping `resolve_door_positions` (as in **R07**) prevents fulfillment of the `door_positions` target, even with `split_axes` and `assembled_plan` in inventory.  

**Applicability:**  
- Required when the deliverable is `door_positions` and `resolve_door_positions` is not in `starting_stock`.  
- Depends on prior completion of `stitch_sheets` (for `assembled_plan`) and `split_intersections` (for `split_axes`).  

**Unresolved Cases:**  
- Untested: Whether `resolve_door_positions` requires `wall_solids` or `door_positions` from another source.  
- Evidence rules out: Using `publish` before `resolve_door_positions` (as in **R07**, where publication failed despite `split_axes`).  

**Alternative Explanations:**  
- The failure in **R07** could also stem from missing inputs to `resolve_door_positions`, but the trajectory does not confirm this.
