---
name: dependency-r06-r09
description: |
  Provisional Skill: Dictionary Attachment Workflow
---

### Provisional Skill: Dictionary Attachment Workflow

**Established Rule:**  
To attach the account dictionary (`dictionary_attached`), first ensure `source_rows` are available by expanding the store (`expand_store`). This step was necessary in trajectory **R09** because `source_rows` were not present in the initial `starting_stock` and could only be obtained via `expand_store`.

**Applicability:**  
This applies when `source_rows` are missing from the worksheet and the task requires `dictionary_attached`. The evidence shows that `expand_store` was required to unlock `source_rows` in this case, enabling subsequent dictionary attachment.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be obtained via other expansions (e.g., `expand_account` or `expand_period`)? The trajectory does not test this.  
- **Alternative Paths:** If `source_rows` were already present in `starting_stock`, `expand_store` might be skipped. However, this case does not confirm that scenario.  

**Observations from R09:**  
- `expand_store` → unlocked `source_rows` (required for `load_dictionary`).  
- `load_dictionary` → directly produced `dictionary_attached` (the required output).  
- Publication succeeded only after `dictionary_attached` was present.  

**Evidence Rules Out:**  
- Attempting `load_dictionary` before `source_rows` are available (as in this case, `source_rows` were missing initially and had to be generated first).  

**Note:** A single trajectory cannot confirm universal dependencies, but this workflow is supported by the observed steps here.
