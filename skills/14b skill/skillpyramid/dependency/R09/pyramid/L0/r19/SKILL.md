---
name: dependency-r09-r19
description: |
  Provisional Skill: Dictionary Attachment Precedence
---

### Provisional Skill: Dictionary Attachment Precedence

**Supported Rule:**  
To satisfy a work order requiring `dictionary_attached`, the `load_dictionary` tool must be applied **before** attempting publication. This is evidenced by the failed publication in trajectory **R19**, where the required output `dictionary_attached` was never generated despite successful expansion of the account group (`account_expanded`).

**Applicability:**  
- **Required Output Dependency:** The task success condition explicitly demands `dictionary_attached` as the deliverable.  
- **Observation:** In R19, the `publish` action failed because the worksheet lacked `dictionary_attached`, even though other outputs like `account_expanded` and `source_rows` were present.  
- **Unresolved Case:** The trajectory does not test whether `load_dictionary` would succeed if applied, as the order was terminated after the failed publication.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** Publishing without `dictionary_attached` is invalid (per R19's terminal failure).  
- **Untested:** Whether `load_dictionary` would resolve the task if applied before `publish` (e.g., by attaching the dictionary).  

**Alternative Explanations Preserved:**  
- The supplier's batch might already include the dictionary, but this is not indicated in the starting_stock or available_outputs.  
- The `load_dictionary` tool might require prerequisites (e.g., `account_index`) not present in R19, but this is unverified.  

**Actionable Insight:**  
For tasks requiring `dictionary_attached`, prioritize `load_dictionary` after account expansion (`expand_account`) and before `publish`. Reuse existing outputs like `account_expanded` to avoid redundant steps.
