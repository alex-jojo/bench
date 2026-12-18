---
name: dependency-fp03-r04
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** To deliver "walls_with_openings," the sequence **extrude_walls → cut_openings** must precede **publish**, and **resolve_door_positions** must be completed before **cut_openings**.  

**Applicability:**  
- The trajectory **rules out** skipping **extrude_walls** (which generates "wall_solids") and **cut_openings** (which produces "walls_with_openings") as critical steps. The absence of these in the workflow caused the publication rejection.  
- **Resolve_door_positions** (producing "door_positions") is a prerequisite for **cut_openings**, as evidenced by the trajectory’s inclusion of "door_positions" in the final inventory but not "walls_with_openings."  

**Unresolved Cases:**  
- The trajectory does not confirm whether **trace_rooms** or **build_floor_slabs** are required for the final deliverable. These steps may be irrelevant or context-dependent.  
- The failure could stem from missing tools (e.g., **cut_openings**) or incorrect ordering, but the evidence does not distinguish between these possibilities.  

**Citation:**  
- Trajectory **R04** shows "walls_with_openings" is absent from the final inventory, while "door_positions" is present, indicating a gap between resolving door positions and cutting openings.  
- The **publish** step failed due to missing "walls_with_openings," confirming the necessity of **cut_openings** in the workflow.
