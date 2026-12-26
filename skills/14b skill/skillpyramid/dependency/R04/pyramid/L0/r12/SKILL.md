---
name: dependency-r04-r12
description: |
  Provisional Skill: Dictionary Attachment Dependency
---

### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule:**  
To attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed first to establish the mapping between source accounts and supplier records. This ensures the dictionary has valid reference keys before attachment.

**Applicability:**  
- **Required Prerequisite:** `index_accounts` → `load_dictionary`  
- **Observed in Trajectory R12:** The attempt to call `load_dictionary` failed with a `candidate_void` after expanding account and period groups but before indexing accounts. This suggests the absence of `account_index` (produced by `index_accounts`) invalidated the dictionary attachment.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `load_dictionary` succeed if `index_accounts` is called *after* `load_dictionary`? (Not ruled out by this evidence.)  
- **Evidence-Ruled Out:** Using `load_dictionary` without first completing `index_accounts` is invalid in this context.  

**Alternative Explanations Preserved:**  
The failure might also depend on other untested factors (e.g., missing `source_rows` or incomplete group expansions). However, the trajectory confirms that `index_accounts` is a critical predecessor for `load_dictionary` in this task configuration.  

**Cited Trajectory:** R12 (steps 1–4; terminal failure on `load_dictionary`).
