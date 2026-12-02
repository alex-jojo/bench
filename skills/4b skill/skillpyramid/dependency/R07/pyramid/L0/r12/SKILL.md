---
name: dependency-r07-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `index_accounts` tool requires the `dictionary_attached` output to be present before it can be applied. Applying `index_accounts` without `dictionary_attached` results in a candidate void, as evidenced by the trajectory where `index_accounts` failed with `candidate_void` despite available data.  

**Observed Conditions:**  
- The `index_accounts` operation was applied but voided, indicating a missing prerequisite.  
- The `dictionary_attached` output was not explicitly used in the trajectory, which is a prerequisite for `index_accounts` (implied by the tool's purpose of linking accounts to supplier records).  
- The `source_rows` were available after `expand_store`, but this alone does not resolve the failure, as the dictionary attachment is critical.  

**Untested Possibility:**  
Applying `load_dictionary` before `index_accounts` might resolve the void, but this was not tested in the trajectory.  

**Ruled-Out Explanation:**  
The failure of `index_accounts` cannot be attributed to missing data (e.g., `source_rows` or `account_expanded`) but to the absence of `dictionary_attached`, which is a structural prerequisite for the tool.  

**Alternative Explanations:**  
- The `dictionary_attached` might have been present but not detected in the observations.  
- The `index_accounts` tool could have failed due to internal constraints unrelated to the dictionary, though this is not supported by the evidence.  

**Applicability:**  
This skill applies to work orders requiring `index_accounts` where the `dictionary_attached` output is not explicitly provided, necessitating its explicit use before proceeding.
