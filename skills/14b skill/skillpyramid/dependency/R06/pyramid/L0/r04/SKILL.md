---
name: dependency-r06-r04
description: |
  Provisional Skill: Account Index Handoff Optimization
---

### Provisional Skill: Account Index Handoff Optimization

**Supported Rule:**  
When the target deliverable is the `account_index` (linking source accounts to supplier keys), the `index_accounts` tool is both necessary and sufficient to complete the task, provided the `dictionary_attached` prerequisite is already satisfied. This is confirmed by trajectory **R04**, where `index_accounts` was executed once and immediately enabled successful publication.

**Applicability:**  
- **Prerequisite Check:** The starting stock must include `dictionary_attached` (as in R04). If absent, `load_dictionary` would be required first.  
- **Output Validation:** The presence of `account_index` in available outputs (post-`index_accounts`) directly triggers publication success, as observed in step 4 of R04.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Tools like `expand_account`, `map_lines`, or `aggregate` are unnecessary here. Their absence in R04’s successful path, combined with the explicit requirement for `account_index`, confirms they do not contribute to this specific deliverable.  
- **Untested:** Whether alternative workflows (e.g., `load_dictionary` + `index_accounts`) could also succeed if `dictionary_attached` were missing. This remains unresolved due to lack of evidence.  

**Limitations:**  
A single trajectory cannot confirm that `index_accounts` is *always* sufficient. Other scenarios (e.g., missing prerequisites, conflicting operations) may require additional steps.  

**Cited Evidence:**  
- Trajectory **R04** (steps 2–4): `index_accounts` → `account_index` → `publish` (accepted).  
- Terminal outcome: `task_success = true`, `correct_submission = true`.
