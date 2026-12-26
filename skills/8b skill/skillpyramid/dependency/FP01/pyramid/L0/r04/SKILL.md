---
name: dependency-fp01-r04
description: |
  Provisional Skill: **Resolving Door Positions Precedes Cutting Openings, But Requires Explicit Cutting Step**
---

### Provisional Skill: **Resolving Door Positions Precedes Cutting Openings, But Requires Explicit Cutting Step**

**Supported Rules:**  
1. **resolve_door_positions** is a prerequisite for **cut_openings**, as locating openings in model coordinates is necessary before cutting them.  
2. **cut_openings** is the only tool that produces **walls_with_openings**, the required deliverable.  
3. **trace_rooms** and **build_floor_slabs** are unrelated to the target output and do not contribute to the required deliverable.  

**Applicability:**  
- This rule applies when the target is **walls_with_openings** and the starting inventory includes **door_positions** (from resolve_door_positions).  
- It applies to workflows where **cut_openings** is missing, leading to publication rejection.  

**Unresolved Cases:**  
- **resolve_door_positions** alone does not suffice to produce **walls_with_openings**; **cut_openings** must be explicitly called.  
- The trajectory’s rejection (task_success: false) confirms that **cut_openings** was omitted, even though **door_positions** existed.  

**Evidence:**  
- Trajectory **R04** (FP01) executed **resolve_door_positions** (step 1) but skipped **cut_openings**, resulting in **walls_with_openings** being absent at publication (step 4).  
- **trace_rooms** and **build_floor_slabs** were performed but are irrelevant to the required output.  

**Alternative Explanations:**  
- **cut_openings** might depend on additional inputs (e.g., wall_solids or wall_network) not explicitly listed in the starting stock.  
- The **assembled_plan** or **wall_network** could theoretically enable **cut_openings**, but the trajectory’s failure suggests these were not sufficient.  

**Conclusion:**  
The sequence **resolve_door_positions → cut_openings** is necessary, but **cut_openings** must be explicitly invoked. This trajectory demonstrates that omitting **cut_openings** invalidates the deliverable, even with prior steps.
