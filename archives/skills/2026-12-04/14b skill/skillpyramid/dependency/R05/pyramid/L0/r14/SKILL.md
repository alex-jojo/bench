---
name: dependency-r05-r14
description: |
  Provisional Skill: `load_dictionary` must precede `index_accounts`
---

### Provisional Skill: `load_dictionary` must precede `index_accounts`

**Observations:**  
- In trajectory R14, applying `index_accounts` without first attaching the dictionary (`load_dictionary`) caused an irreversible failure (`candidate_void`).  
- The `index_accounts` tool's description requires linking source accounts to supplier record keys, which likely depends on the dictionary being attached for mapping.  
- The `load_dictionary` tool is not in the `starting_stock`, so it must be explicitly called before `index_accounts`.

**Applicability:**  
- **Required prerequisite:** `load_dictionary` must be applied before `index_accounts` to avoid voiding the candidate.  
- **Unresolved cases:** Whether `index_accounts` alone suffices for the deliverable (source_rows) or if further steps (e.g., `map_lines`) are required.  

**Untested Possibility:**  
- If `load_dictionary` is called first, followed by `expand_account` and `index_accounts`, the `index_accounts` step might succeed, enabling subsequent mapping or aggregation.  

**Evidence Rules Out:**  
- Applying `index_accounts` without `load_dictionary` is invalid, as shown by the void in R14.  

**Alternative Explanations:**  
- The failure in R14 might also depend on untested dependencies (e.g., `expand_account` state), but the dictionary prerequisite is confirmed by the irreversible failure.
