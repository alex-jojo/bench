---
name: dependency-r09-r05
description: |
  Provisional Skill: Mapping Lines for Reporting-Line Detail
---

### Provisional Skill: Mapping Lines for Reporting-Line Detail

**Supported Rule:**  
When the deliverable requires `mapped_rows` (assigning reporting lines to source accounts), the necessary processing sequence is:  
1. **Load the account dictionary** (`load_dictionary`) to attach the supplier's reference data.  
2. **Expand the account group** (`expand_account`) to expose source rows for mapping.  
3. **Map lines** (`map_lines`) to assign reporting lines to each original posting.  

**Applicability:**  
This sequence was validated in trajectory **R05**. The `load_dictionary` and `expand_account` steps ensured prerequisites (dictionary attachment and source rows) were met before `map_lines` could generate `mapped_rows`. Publication succeeded immediately after mapping, confirming the deliverable was complete.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `map_lines` be applied without explicitly expanding the account group if `source_rows` are already available via `starting_stock`?  
- **Evidence-Ruled-Out Case:** The trajectory confirms that `map_lines` cannot be applied before `expand_account` (as `source_rows` were not available until after expansion).  

**Alternative Explanations:**  
While this sequence worked for R05, other trajectories might require different prerequisites (e.g., `index_accounts` or `load_dictionary` might be redundant if the workbook already contains the dictionary). However, the observed steps in R05 align with the public interface's dependency rules.  

**Cited Observations:**  
- Trajectory **R05** steps 1–4 show the sequence `load_dictionary` → `expand_account` → `map_lines` → `publish` succeeded with no voided candidates.  
- The `available_outputs` after `expand_account` included `source_rows`, which were required for `map_lines`.
