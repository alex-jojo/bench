---
name: dependency-r03-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `load_dictionary` cannot be applied if the dictionary is already attached (as indicated by `dictionary_attached` in `starting_stock`). Attempting to load it again voids the candidate, as shown in trajectory `R14` (step 4).  

**Established Conditions:**  
- The `load_dictionary` tool fails when the dictionary is already attached, voiding the candidate.  
- The `dictionary_attached` output is part of the initial state (`starting_stock`), making redundant calls to `load_dictionary` invalid.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether the dictionary could be reattached via `load_dictionary` under different conditions (e.g., if the dictionary were not initially attached).  
- **Ruled-Out:** The dictionary was already attached at the start, so the failure in `R14` is due to redundant application, not a missing prerequisite.  

**Alternative Explanations:**  
- The failure might stem from an internal system constraint (e.g., single-use processing) rather than a logical error in the tool’s design.  
- The `load_dictionary` tool’s failure could be a side effect of other operations (e.g., `expand_store`), though the trajectory attributes it directly to the tool.  

**Applicability:**  
This rule applies to work orders where `dictionary_attached` is in `starting_stock`, ensuring `load_dictionary` is only used when the dictionary is not already attached.
