---
name: dependency-r11-r14
description: |
  Provisional Skill: Prerequisite Validation for Dictionary Attachment
---

### Provisional Skill: Prerequisite Validation for Dictionary Attachment

**Supported Rule:**  
The `load_dictionary` tool **requires** the `account_index` output to be present before it can succeed. This is inferred from the failure in trajectory R14, where `load_dictionary` caused a voided candidate despite being called after `expand_account` but before `index_accounts` was executed. The absence of `account_index` (produced by `index_accounts`) likely triggered the irreversible failure.

**Applicability:**  
- **Confirmed Dependency:** `load_dictionary` depends on `account_index`.  
- **Actionable Insight:** Always invoke `index_accounts` before `load_dictionary` to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_period` or `expand_store` are prerequisites for `map_lines` (not tested in this trajectory).  
- If `dictionary_attached` (a starting_stock item) interacts with `load_dictionary` differently than implied by the failure.  

**Observations Cited:**  
- In R14, `load_dictionary` failed after `expand_account` but before `index_accounts` (step 4).  
- The terminal state shows `account_index` was never generated, aligning with the missing prerequisite hypothesis.  

**Alternative Explanations Preserved:**  
- The failure might stem from a missing `dictionary_attached` prerequisite (though it was in starting_stock).  
- The `expand_account` output might have been insufficient for `load_dictionary` without additional preprocessing.  

**Rule Boundaries:**  
This skill applies only to cases where `load_dictionary` is used in conjunction with account-indexing workflows. It does not address other tools like `aggregate` or `map_lines` in this context.
