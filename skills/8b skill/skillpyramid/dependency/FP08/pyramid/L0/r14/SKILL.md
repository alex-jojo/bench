---
name: dependency-fp08-r14
description: |
  Skill: Sequential Processing for Walls with Openings
---

### Skill: Sequential Processing for Walls with Openings  
**Rule:** To produce `walls_with_openings`, first trace rooms (`trace_rooms`), then resolve door positions (`resolve_door_positions`), and finally cut openings (`cut_openings`). This sequence ensures wall solids (`wall_solids`) are prepared and door positions are determined before openings are cut.  

**Applicability:**  
- **Tested:** The trajectory (R14) confirms this sequence works under the given starting stock (including `wall_solids`).  
- **Unresolved:** Alternative paths (e.g., skipping `trace_rooms` if door positions are resolved independently) are not ruled out, as this example does not cover all scenarios.  

**Observations:**  
- `trace_rooms` generates `room_boundaries`, which may indirectly inform door placement but is not strictly required for `cut_openings` (which depends on `wall_solids` and `door_positions`).  
- `resolve_door_positions` produces `door_positions`, a prerequisite for `cut_openings`.  
- `cut_openings` succeeds when `wall_solids` and `door_positions` are available, as seen in the trajectory.  

**Ruled Out:**  
- Reordering steps (e.g., cutting openings before resolving door positions) would fail due to missing inputs.  
- Reusing incomplete outputs (e.g., `wall_network` without `wall_solids`) is invalid.  

**Note:** This skill applies to cases where `wall_solids` and `door_positions` are available. Single examples cannot confirm universal rules, but the observed sequence is valid for the given context.
