---
name: dependency-r04-r09
description: |
  Skill: **Expand Period to Enable Indexing**
---

### Skill: **Expand Period to Enable Indexing**

**Supported Rule:**  
To generate the `account_index`, first expand the period group to obtain `source_rows`, as this is a prerequisite for `index_accounts`. This step is critical when `source_rows` are not present in the initial worksheet.

**Applicability:**  
- **Observed Case (Trajectory R09):**  
  The `source_rows` were missing initially. Expanding the period group (`expand_period`) added `source_rows`, enabling the `index_accounts` operation to produce the required `account_index`. This sequence was necessary for publication.  

- **Untested Possibility:**  
  If `source_rows` were already available in the worksheet (e.g., via a different expansion or supplier input), `expand_period` might be skipped. However, this trajectory confirms that `expand_period` is required when `source_rows` are absent.  

**Evidence Rules Out:**  
- Direct use of `index_accounts` without first obtaining `source_rows` via `expand_period` (as attempted in this case, but only after `expand_period` was executed).  

**Unresolved Cases:**  
- Whether other expansions (e.g., `expand_account` or `expand_store`) could indirectly provide `source_rows` in different contexts. This trajectory does not test such alternatives.  

**Action Plan:**  
1. Inspect the worksheet to confirm presence of `source_rows`.  
2. If missing, call `expand_period` to unlock `source_rows`.  
3. Apply `index_accounts` to generate `account_index`.  
4. Publish once the required output is present.  

**Note:** A single trajectory cannot confirm universal dependencies, but this pattern holds for cases where `source_rows` are not preloaded.
