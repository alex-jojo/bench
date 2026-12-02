---
name: dependency-r01-r19
description: |
  Provisional Skill: Dictionary Attachment Dependency
---

### Provisional Skill: Dictionary Attachment Dependency

**Supported Rule:**  
To fulfill a task requiring `dictionary_attached`, the `load_dictionary` tool must be invoked **before** publication. This is confirmed by the trajectory where `expand_account` (producing `account_expanded` and `source_rows`) was performed but `load_dictionary` was omitted, leading to a rejected publication. The required output `dictionary_attached` was never generated.

**Applicability:**  
- **Required for success:** If the target deliverable explicitly demands `dictionary_attached`, `load_dictionary` must be called.  
- **Prerequisite check:** `load_dictionary` requires no prior outputs (per tool description), so it can be executed early in the workflow.  

**Unresolved Cases:**  
- The trajectory does not test whether `load_dictionary` is required if the task target does **not** explicitly name `dictionary_attached`.  
- Alternative paths (e.g., using `inspect` to confirm `dictionary_attached` exists before publication) remain untested.  

**Evidence from Trajectory R19:**  
- `expand_account` was applied successfully (observed outputs: `account_expanded`, `source_rows`).  
- `load_dictionary` was never called, so `dictionary_attached` was missing when `publish` was attempted.  
- The system rejected publication because the required output (`dictionary_attached`) was not present.  

**Conclusion:**  
In tasks requiring `dictionary_attached`, `load_dictionary` is a mandatory step. This example does not rule out scenarios where `dictionary_attached` might already exist in the starting stock, but it confirms that omitting `load_dictionary` when needed will fail publication.
