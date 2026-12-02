---
name: dependency-r06-r14
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Rule**: The `load_dictionary` tool must be called exactly once. Reapplying it after the dictionary is already attached voids the candidate and ends the order.  

**Applicability**:  
- The trajectory shows that `load_dictionary` was called (step 4), but the dictionary was already in the starting stock (`dictionary_attached`). Reapplying it caused an irreversible failure (`candidate_void`), confirming the rule.  
- This rules out the possibility of safely reattaching the dictionary after it is already attached.  

**Untested Possibility**:  
- Could the dictionary be reloaded without voiding the candidate (e.g., via a different tool or workflow)? The evidence does not confirm this; the failure occurred in this instance.  

**Alternative Explanation**:  
- The failure might stem from a conflict between the preloaded dictionary and the tool’s logic, not a universal rule. However, the trajectory’s outcome strongly supports the rule that `load_dictionary` must be called only once.  

**Citation**: Trajectory `R14`, step 4 (`load_dictionary` failure).
