---
name: dependency-r12-r16
description: |
  Provisional Skill for Work Order Completion
---

### Provisional Skill for Work Order Completion

**Supported Rule:**  
To successfully execute `map_lines`, the `load_dictionary` tool must be applied first to attach the account dictionary. This is evidenced by the failure in trajectory **R16**, where `map_lines` caused a void due to missing prerequisites (dictionary not attached). The observation confirms that `map_lines` requires `dictionary_attached` to proceed.

**Applicability:**  
- **Prerequisite Order:** `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish`.  
- **Critical Dependency:** Without `dictionary_attached`, `map_lines` cannot produce `mapped_rows`, which is required for `aggregate` to generate `store_totals` (the deliverable).  

**Unresolved Cases:**  
- Whether `load_dictionary` is strictly required for all `map_lines` operations (e.g., if `account_index` alone suffices).  
- Alternative paths if `dictionary_attached` is not explicitly needed (e.g., if `index_accounts` provides sufficient mapping context).  

**Evidence from R16:**  
- `map_lines` failed when `dictionary_attached` was missing (step 4).  
- `aggregate` was never attempted, as the workflow ended after the void.  
- `store_totals` (required output) was not produced, confirming the dependency chain was incomplete.  

**Preserved Alternatives:**  
- Reordering `load_dictionary` and `index_accounts` (e.g., `index_accounts` first, then `load_dictionary`).  
- Testing if `map_lines` can bypass `dictionary_attached` in cases where `account_index` is fully resolved.  

**Actionable Insight:**  
Always verify `dictionary_attached` is present before invoking `map_lines`. This prevents voiding the candidate and ensures `aggregate` can proceed to meet the deliverable.
