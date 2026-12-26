---
name: dependency-r08-r12
description: |
  Provisional Skill: Dictionary Attachment Dependency
---

### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule**:  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This ensures the batch index linking source accounts to supplier records is available as a prerequisite.

**Applicability**:  
Observed in trajectory **R12**: The attempt to call `load_dictionary` failed after expanding account groups but before indexing accounts. This aligns with the rule that missing prerequisites (like `account_index`) void the candidate.

**Unresolved Cases**:  
- No evidence confirms whether `index_accounts` is strictly required for `load_dictionary` in all scenarios. Alternative paths (e.g., dictionary attachment without indexing) remain untested.  
- The trajectory does not clarify if `load_dictionary` could succeed with other prerequisites (e.g., `mapped_rows` or `store_totals`).  

**Key Observations**:  
- `load_dictionary` failed when called after `expand_account` and `expand_store` but before `index_accounts`.  
- The required output `dictionary_attached` was never achieved in this episode.  

**Actionable Insight**:  
Prioritize `index_accounts` before `load_dictionary` to satisfy prerequisites for dictionary attachment.
