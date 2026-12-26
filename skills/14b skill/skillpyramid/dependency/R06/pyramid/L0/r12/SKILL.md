---
name: dependency-r06-r12
description: |
  Provisional Skill: Prerequisite Validation for Indexing
---

### Provisional Skill: Prerequisite Validation for Indexing

**Supported Rule:**  
The `index_accounts` operation requires prerequisite outputs (e.g., `dictionary_attached` or `mapped_rows`) to succeed. In trajectory **R12**, attempting `index_accounts` directly after `expand_store` failed with a `candidate_void`, indicating missing dependencies. This establishes that **`index_accounts` cannot be applied without prior preparation** of necessary data structures.

**Applicability:**  
- **Ruled Out:** Applying `index_accounts` without first attaching the account dictionary (`load_dictionary`) or mapping source rows (`map_lines`) is invalid in this context.  
- **Untested Possibility:** If `load_dictionary` or `map_lines` had been executed before `index_accounts`, success might have been achievable. However, this remains unverified in this trajectory.

**Unresolved Cases:**  
- No evidence confirms whether `index_accounts` depends on `dictionary_attached` or `mapped_rows` specifically. Alternative dependencies (e.g., `period_expanded`) are not ruled out.  
- A single failure does not establish a universal rule; other trajectories may show different dependencies.  

**Observations Cited:**  
- Trajectory **R12** failed at step 4 (`index_accounts`) due to `candidate_void`, with `dictionary_attached` and `mapped_rows` missing from `available_outputs`.  
- `load_dictionary` and `map_lines` were not invoked, suggesting their outputs were untested as prerequisites.
