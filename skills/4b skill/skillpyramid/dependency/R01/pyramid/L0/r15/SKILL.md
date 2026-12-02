---
name: dependency-r01-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the `map_lines` tool cannot be applied without the presence of `source_rows`, which is not available in the initial state. The failure of `map_lines` (step 4) confirms that `source_rows` is a prerequisite for this operation.  

**Observed Conditions:**  
- The `load_dictionary` tool succeeded, attaching the account dictionary (`dictionary_attached`).  
- The `map_lines` tool failed with `candidate_void`, indicating a missing prerequisite (`source_rows`).  
- The required output `store_totals` was not generated, as the `aggregate` tool was never used.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `source_rows` can be generated via an unlisted tool or a different workflow (e.g., through `expand_account` or `expand_period`).  
- **Ruled-Out:** The use of `map_lines` without `source_rows` is invalid, as the trajectory’s failure confirms this dependency.  

**Alternative Explanations:**  
- The failure could also stem from an incorrect order of operations (e.g., `map_lines` requiring prior expansion of accounts or periods).  
- The `aggregate` tool might be necessary to generate `store_totals`, but its omission suggests a missing step in the workflow.  

**Applicability:**  
This skill applies to workflows where `map_lines` is used, requiring `source_rows` to be present. It highlights the importance of prerequisite checks and the necessity of `aggregate` for final output.
