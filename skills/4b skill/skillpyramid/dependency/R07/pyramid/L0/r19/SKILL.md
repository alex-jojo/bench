---
name: dependency-r07-r19
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Account Index Generation Requires Preprocessing Outputs**  
The observations establish that the required output `account_index` was not generated, and the publication was rejected. The tool `index_accounts` (which produces `account_index`) was not applied in the trajectory, despite the availability of `account_expanded`, `period_expanded`, and `source_rows` (after `expand_store`). This suggests that the missing prerequisite for `index_accounts` (e.g., unprocessed `source_rows` or incomplete grouping) was not resolved, or the tool was not selected.  

**Tested Rule**:  
- **Publication fails if `account_index` is missing** (confirmed by the rejected `publish` action).  
- **`index_accounts` must be applied to generate `account_index`** (untested possibility: `index_accounts` was applied but failed, but no evidence supports this).  

**Untested Possibility**:  
- The `index_accounts` tool could have been applied successfully, but the required grouping keys (e.g., `source_rows` or `account_expanded`) were not properly aligned with the supplier’s batch.  

**Evidence-Ruled-Out Case**:  
- The `index_accounts` tool was not used, as no `account_index` was produced, and the trajectory did not include its invocation.  

**Alternative Explanation**:  
- The `index_accounts` tool may have been applied but failed due to unobserved constraints (e.g., invalid input formatting), though this remains unverified.  

**Applicability**:  
This skill applies to work orders requiring batch indexing where prerequisites (e.g., expanded groups or mapped rows) must be explicitly processed before `index_accounts` can generate the required output.
