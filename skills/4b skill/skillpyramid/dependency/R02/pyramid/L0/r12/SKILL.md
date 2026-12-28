---
name: dependency-r02-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The `index_accounts` tool requires the `dictionary_attached` output to be present before it can be applied. The failure of `index_accounts` in trajectory R12 (step 4) confirms that the absence of `dictionary_attached` (a prerequisite not explicitly addressed in the initial setup) invalidates the tool's execution, even when `source_rows` and `account_expanded` are available.  

**Established Conditions:**  
- The `index_accounts` tool cannot proceed without `dictionary_attached`.  
- The `dictionary_attached` output is not part of the starting stock or explicitly loaded in this trajectory.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Whether `dictionary_attached` is strictly required for `index_accounts` (e.g., could the tool function without it in a different context?).  
- **Ruled-Out:** The assumption that `index_accounts` can operate without `dictionary_attached` (as in this case) is invalid, as the tool's execution was voided due to missing prerequisites.  

**Alternative Explanations:**  
- The failure might also stem from unresolved dependencies (e.g., incomplete mapping of `source_rows` to accounts), but the immediate cause identified in the observation is the absence of `dictionary_attached`.  
- The order of operations (expanding `store` and `account` before loading the dictionary) may have prioritized other steps, but the tool's failure directly ties to the missing dictionary.  

**Applicability:**  
This rule applies to workflows requiring `index_accounts` where `dictionary_attached` is not preloaded, ensuring the tool's prerequisites are explicitly met.
