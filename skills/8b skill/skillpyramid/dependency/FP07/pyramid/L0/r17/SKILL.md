---
name: dependency-fp07-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule:** To deliver "walls_with_openings," the sequence **extrude_walls → cut_openings** must be executed, and **wall_solids** must be present as an input to **cut_openings**.  

### Observations:  
1. **Established:**  
   - The trajectory failed to produce **walls_with_openings** (the required output), as it was not in the final inventory.  
   - **cut_openings** (which produces **walls_with_openings**) was never executed.  
   - **extrude_walls** (which generates **wall_solids**) was also not performed, meaning **wall_solids** was absent from the inventory.  

2. **Ruled Out:**  
   - The attempt to publish prematurely (before **walls_with_openings**) was rejected, confirming that the deliverable was incomplete.  
   - **wall_solids** was not generated, making **cut_openings** inapplicable.  

3. **Untested Possibilities:**  
   - Could **cut_openings** be executed without **extrude_walls**? The evidence rules this out, as **cut_openings** requires **wall_solids** as an input (per the tool’s description).  
   - Could alternative steps (e.g., **resolve_door_positions**) bypass the need for **extrude_walls**? No evidence supports this; the required output **walls_with_openings** depends on wall solids.  

### Applicability:  
This rule applies to instances where **walls_with_openings** is the target deliverable. It is invalid to assume this sequence is always required, as other workflows might exist, but the evidence here confirms it is necessary in this context.  

### Resolved Cases:  
- **Publication failure** in trajectory R17 directly validates the necessity of **extrude_walls → cut_openings**.  
- **wall_solids** absence confirms **cut_openings** could not proceed.  

### Unresolved Cases:  
- Whether **wall_solids** could be derived from other outputs (e.g., **assembled_plan** or **wall_axes**) is untested.  
- Alternative paths to **walls_with_openings** (e.g., modifying **source_sheets** directly) remain unexplored.
