---
name: dependency-r07-r14
description: |
  Provisional Skill: Dictionary Attachment Redundancy
---

### Provisional Skill: Dictionary Attachment Redundancy  
**Rule:** If `dictionary_attached` is already present in `available_outputs`, attempting to call `load_dictionary` will void the candidate.  
**Applicability:** This applies when the initial `starting_stock` includes `dictionary_attached` and the workflow includes redundant `load_dictionary` steps.  
**Unresolved Cases:** If `dictionary_attached` is absent initially, `load_dictionary` may still be required. This instance only rules out redundancy, not absence.  
**Cited Evidence:** Trajectory R14 shows `load_dictionary` failed after `dictionary_attached` was already in `starting_stock`, voiding the candidate.  

**Alternative Explanations:**  
- The failure might stem from a tool-specific conflict (e.g., `load_dictionary` overwrites existing data).  
- The order of operations (e.g., expanding groups before loading the dictionary) could influence outcomes.  

**Tested vs. Untested:**  
- **Ruled Out:** Redundant `load_dictionary` steps are invalid when `dictionary_attached` exists.  
- **Untested:** Whether `load_dictionary` is mandatory if `dictionary_attached` is absent.
