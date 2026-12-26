---
name: dependency-r03-r13
description: |
  Provisional Skill: Period Expansion Prerequisites
---

### Provisional Skill: Period Expansion Prerequisites

**Supported Rule:**  
Expanding the period group (`expand_period`) requires completing prerequisite operations (e.g., [reuse skill: index-accounts | when: account index needed | provides: account_index] or `map_lines`) before attempting it. This is inferred from the failure in trajectory **R13** when `expand_period` was attempted without prior preparation, leading to an irreversible void. The system's feedback indicates that missing prerequisites invalidate the operation.

**Applicability:**  
- **Required Output:** `period_expanded` (target for "Period handoff").  
- **Critical Dependency:** Ensure [reuse skill: index-accounts | when: account index needed | provides: account_index] or `map_lines` are completed before calling `expand_period`.  
- **Observations:** In R13, `expand_store` succeeded, but `expand_period` failed, suggesting dependencies not met (e.g., no `account_index` or `mapped_rows` in available outputs at step 4).

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` succeed if [reuse skill: index-accounts | when: account index needed | provides: account_index] or `map_lines` are completed first? (Not confirmed in this trajectory.)  
- **Alternative Explanations:** The failure might also depend on untested factors (e.g., worksheet state post-`expand_store`, or missing dictionary mappings).  

**Key Takeaway:**  
A single failure (R13) rules out direct `expand_period` without prerequisites but does not confirm that all such dependencies are universally required. Future tasks should test whether prerequisite steps (e.g., [reuse skill: index-accounts | when: account index needed | provides: account_index]) enable `expand_period` success.
