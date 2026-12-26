---
name: dependency-r04-r11
description: |
  Provisional Skill: Account Expansion Prerequisites
---

### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires the presence of `source_rows` on the worksheet. In this case, the attempt to call `expand_account` after `index_accounts` and `load_dictionary` failed, indicating that `source_rows` (or a prerequisite for them) were missing. This suggests that `map_lines` (which produces `mapped_rows` and replaces `source_rows`) may be a required prerequisite for `expand_account`.

**Applicability:**  
- **Established by Observations:**  
  - The trajectory shows `expand_account` resulted in a `candidate_void` after `index_accounts` and `load_dictionary`, implying a missing prerequisite.  
  - `source_rows` were initially missing from `available_outputs`, and `map_lines` (which generates `mapped_rows`) was never called.  

- **Untested Possibility:**  
  - `source_rows` might already be present in the base worksheet without requiring `map_lines` (e.g., if the base worksheet contains raw data). This case is not ruled out by the evidence.  

- **Evidence-Ruled-Out Possibility:**  
  - `expand_account` can succeed without ensuring `source_rows` are available (or their equivalent). The failure here directly contradicts this.  

**Unresolved Cases:**  
- Whether `source_rows` are inherently present in the base worksheet or always require `map_lines` to generate them.  
- If alternative tools (e.g., `aggregate` or `expand_store`) could indirectly enable `expand_account` by modifying the worksheet state.  

**Trajectory Reference:**  
- **ID:** R11  
- **Key Observation:** `expand_account` failed after `index_accounts` and `load_dictionary`, with `source_rows` missing from `available_outputs`.  

**Actionable Insight:**  
To safely call `expand_account`, verify that `source_rows` are available (via `map_lines` if necessary) and that no prior operations have voided the candidate. This example does not confirm a universal rule but highlights a critical dependency in this context.
