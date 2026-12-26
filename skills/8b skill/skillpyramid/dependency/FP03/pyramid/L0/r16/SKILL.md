---
name: dependency-fp03-r16
description: |
  Provisional Skill: Wall Openings Workflow
---

### Provisional Skill: Wall Openings Workflow  
**Rule:** To produce `walls_with_openings`, first build wall footprints (`build_wall_footprints`), extrude walls into solids (`extrude_walls`), resolve door positions (`resolve_door_positions`), then cut openings (`cut_openings`). This sequence is required when the starting inventory lacks `wall_solids` or `door_positions`.  

**Applicability:**  
- **Established by observations:** In trajectory R16, the workflow succeeded because intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) were generated in order, enabling `cut_openings` to complete.  
- **Untested possibility:** Could `resolve_door_positions` be skipped if openings are defined elsewhere? The evidence rules this out here, as `door_positions` was a required input for `cut_openings`.  
- **Alternative explanation:** If `wall_solids` were already present, `build_wall_footprints` might be redundant. However, the starting stock in R16 included `wall_network` but not `wall_footprints`, necessitating its inclusion.  

**Resolution:** This skill applies when `walls_with_openings` is the target and the inventory lacks critical intermediates. Reordering steps or omitting tools risks failure, as seen in R16’s dependency chain.
