---
name: dependency-r08-r14
description: |
  Provisional Skill: Indexing Accounts Requires Dictionary Attachment
---

### Provisional Skill: Indexing Accounts Requires Dictionary Attachment

**Supported Rule:**  
The `index_accounts` operation must be preceded by `load_dictionary` to attach the account dictionary. The trajectory shows that attempting `index_accounts` without this prerequisite caused a permanent void (observed in step 4). This establishes that the dictionary is necessary for indexing.

**Applicability:**  
If `dictionary_attached` is missing, `index_accounts` will fail. This is critical for workflows requiring account indexing, as the dictionary provides mapping data.

**Unresolved Cases:**  
- **Untested Possibility:** Could `index_accounts` succeed if `load_dictionary` is applied *after* `index_accounts`? The evidence does not rule this out, but the single-use nature of processing suggests prerequisites must be met before the operation.  
- **Alternative Explanation:** The failure might stem from an incomplete or invalid `account_index` (already present in starting_stock), but this is not confirmed. The trajectory does not test this hypothesis.

**Observations from R14:**  
- `index_accounts` caused a void, confirming it requires unmet prerequisites.  
- `load_dictionary` was never attempted, leaving its role untested.  
- The required output `source_rows` was never generated, indicating the workflow failed before publication.  

**Actionable Insight:**  
Always verify `dictionary_attached` exists before invoking `index_accounts`. This avoids voiding the candidate and ensures indexing can proceed.
