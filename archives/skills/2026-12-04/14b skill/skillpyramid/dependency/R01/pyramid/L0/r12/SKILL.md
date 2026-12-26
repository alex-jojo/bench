---
name: dependency-r01-r12
description: |
  Provisional Skill: Dictionary Attachment Prerequisites
---

### Provisional Skill: Dictionary Attachment Prerequisites

**Rule:**  
To successfully attach the account dictionary (`dictionary_attached`), the `index_accounts` operation must be completed before invoking `load_dictionary`. This ensures the batch index linking source accounts to supplier records is established as a prerequisite.

**Applicability:**  
- Observed in trajectory **R12**: The attempt to call `load_dictionary` (Step 4) resulted in an irreversible failure (`candidate_void`). At that point, the `account_index` output was not present in `available_outputs`, indicating the prerequisite `index_accounts` had not been executed.  
- The `index_accounts` tool was not used in this trajectory, leaving the dictionary attachment incomplete.

**Unresolved Cases:**  
- No evidence confirms whether `load_dictionary` could succeed if `index_accounts` were executed first. This remains untested in the provided trajectory.  
- Alternative explanations (e.g., `load_dictionary` might not require `index_accounts`) are not ruled out by this data alone, as the failure could stem from other unobserved factors (e.g., missing supplier data).

**Key Observations:**  
- `load_dictionary` failed when called without `account_index` in the worksheet.  
- The required output `dictionary_attached` was never achieved in this episode.  
- The trajectory ended with `work_order_ended: true` and `task_success: false`, confirming the failure to meet the deliverable.  

**Actionable Insight:**  
Future tasks requiring `dictionary_attached` should prioritize executing `index_accounts` before `load_dictionary` to avoid voiding the candidate.
