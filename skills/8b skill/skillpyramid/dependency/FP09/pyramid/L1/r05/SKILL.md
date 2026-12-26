---
name: dependency-fp09-r05
description: |
  Provisional Skill: Wall Openings Workflow with Reused Wall Network Construction
---

### Provisional Skill: Wall Openings Workflow with Reused Wall Network Construction  
**Rule:** To produce `walls_with_openings`, first execute `[reuse skill: wall-network-calibration-and-construction | when: wall_network needed | provides: wall_network]`, then proceed with `build_wall_footprints`, `extrude_walls`, `resolve_door_positions`, and finally `cut_openings`. This sequence ensures wall solids are generated, door positions are resolved, and openings are cut using a shared wall network construction pattern.  

**Applicability:**  
- **Required Inputs:** `wall_network` (from `wall-network-calibration-and-construction`), `wall_footprints` (from `build_wall_footprints`), `wall_solids` (from `extrude_walls`), and `door_positions` (from `resolve_door_positions`) are prerequisites for `cut_openings`.  
- **Observations:** Trajectory R05 (FP09) validates this sequence, with each step incrementally adding necessary outputs to the inventory. The `cut_openings` step directly produces the target output `walls_with_openings`, confirmed by the publication acceptance.  

**Unresolved Cases:**  
- **Alternative Order:** Could `resolve_door_positions` be executed before `extrude_walls`? The evidence does not test this, so it remains untested.  
- **Dependencies:** The role of `wall_network` (produced by the reused skill) in `resolve_door_positions` is now explicitly sourced from the shared construction process.  

**Excluded Possibility:**  
- **Missing Precedence:** Attempting `cut_openings` without `wall_solids` or `door_positions` would fail, as shown by the irreversible failure rule in the context.  

**Note:** This skill is provisional and applies to cases with similar starting_stock and target outputs. Single examples cannot establish universal rules.
