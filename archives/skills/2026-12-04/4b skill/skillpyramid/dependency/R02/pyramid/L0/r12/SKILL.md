---
name: dependency-r02-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The tool `index_accounts` requires the presence of `source_rows` in the available outputs to be applied successfully. The trajectory demonstrates that attempting to use `index_accounts` without `source_rows` results in a permanent void of the candidate, confirming that `source_rows` is a prerequisite for this operation.  

**Established Conditions:**  
- The `index_accounts` tool failed in trajectory `R12` due to the absence of `source_rows` in the available outputs.  
- The failure occurred during step 4, after `expand_account` and `expand_store` were successfully applied, but before `source_rows` was available.  

**Tested vs. Untested Possibilities:**  
- **Ruled Out:** `index_accounts` cannot be applied without `source_rows` being present. The trajectory explicitly shows that missing `source_rows` causes the tool to void the candidate.  
- **Untested:** Whether `source_rows` can be generated or inferred through alternative workflows (e.g., via `map_lines` or `load_dictionary`) is unverified. The trajectory does not explore this path.  

**Alternative Explanations:**  
- The failure might stem from an incomplete dependency chain (e.g., `source_rows` was not explicitly provided or derived from another step).  
- The tool might have required additional parameters not accounted for in the initial setup.  

**Key Rule:**  
`index_accounts` is only applicable if `source_rows` is available in the worksheet.
