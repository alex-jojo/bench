---
name: dependency-r10-r14
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that **expanding the store group** (`expand_store`) is a valid, non-fatal operation that produces `store_expanded` without voiding the candidate. However, **loading the dictionary** (`load_dictionary`) is explicitly ruled out as a successful action in this context, as it resulted in a `candidate_void` error, even though the dictionary was initially present in `starting_stock`.  

**Observed Conditions:**  
- `expand_store` succeeded, adding `store_expanded` to available outputs.  
- `load_dictionary` failed, voiding the candidate and ending the order, despite the dictionary being in `starting_stock`.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Untested:** The failure of `load_dictionary` could stem from an untested dependency (e.g., the dictionary was already attached, and re-attaching is invalid).  
- **Ruled-Out:** The dictionary was not missing, as `dictionary_attached` was in `starting_stock`, so the failure must relate to a tool-specific constraint (e.g., single-use processing or invalid reapplication).  

**Alternative Explanations:**  
- The `load_dictionary` failure may be due to a tool-specific rule (e.g., the dictionary must be loaded only once).  
- The `candidate_void` could result from a conflict between the dictionary and existing data, though no evidence confirms this.  

**Supported Rule:**  
`expand_store` is safe to apply when the store group is exposed, as it does not void the candidate.  
**Applicability:** This rule applies to work orders where store expansion is required and the dictionary is already attached.  
**Unresolved Case:** The cause of `load_dictionary` failure remains ambiguous, requiring further testing with different dictionary states.
