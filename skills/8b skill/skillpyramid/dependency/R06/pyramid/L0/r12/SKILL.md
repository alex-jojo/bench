---
name: dependency-r06-r12
description: |
  Provisional Skill: **Dictionary Attachment as a Prerequisite for Indexing Accounts**
---

### Provisional Skill: **Dictionary Attachment as a Prerequisite for Indexing Accounts**

**Supported Rule:**  
Before invoking `index_accounts`, the `load_dictionary` tool must be applied to attach the account dictionary to the workbook. This is necessary to establish the linkage between source accounts and supplier record keys.

**Applicability:**  
This rule applies when the target deliverable requires an `account_index` and the `dictionary_attached` output is not yet present on the worksheet. It resolves the dependency gap identified in trajectory R12, where the `index_accounts` step failed due to missing prerequisites.

**Observations:**  
- **Trajectory R12** failed at `index_accounts` (step 4) with a `candidate_void` status, indicating the operation was voided due to missing prerequisites.  
- The `dictionary_attached` output was not present in the `available_outputs` list at the time of the failed step, as `load_dictionary` was never called.  
- The `source_rows` became available after `expand_store` (step 3), but this alone was insufficient to satisfy `index_accounts` requirements.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** While this trajectory rules out `dictionary_attached` as the sole missing prerequisite, other untested dependencies (e.g., `mapped_rows` or `account_expanded` state) could theoretically affect `index_accounts`.  
- **Order of Operations:** The sequence of expanding groups (`expand_period`, `expand_store`) may interact with `index_accounts` in ways not yet observed, but the failure here confirms that `load_dictionary` is critical.  

**Caveats:**  
- A single failure does not confirm a universal "always" rule; other trajectories might succeed without `load_dictionary` under different conditions.  
- This rule is specific to the "Account index handoff" work order and may not generalize to all indexing tasks.  

**Citation:**  
Trajectory ID: `R12` (failed due to missing `dictionary_attached` when invoking `index_accounts`).
