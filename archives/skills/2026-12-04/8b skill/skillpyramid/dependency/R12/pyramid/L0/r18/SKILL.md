---
name: dependency-r12-r18
description: |
  Provisional Skill: **Period Expansion Precedence**
---

### Provisional Skill: **Period Expansion Precedence**
**Supported Rule:**  
When the required deliverable includes `period_expanded`, the `expand_period` tool must be executed **before** the `publish` tool. This ensures the worksheet meets the target state of having the period key materialized.  

**Applicability:**  
This rule applies to work orders requiring `period_expanded` as a deliverable. It is triggered when the `publish` tool is attempted without confirming `period_expanded` is in `available_outputs`.  

**Observations:**  
- In trajectory **R18**, the `publish` step failed because `period_expanded` was not generated (steps 1–4 omitted `expand_period`).  
- The `expand_account` and `expand_store` steps were performed, but they are unrelated to the required `period_expanded` output.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_period` be deferred until after other operations (e.g., `map_lines` or `aggregate`) if the deliverable only required `store_expanded` or `mapped_rows`?  
- **Ruled Out:** Publishing without `period_expanded` directly violates the deliverable requirement, as evidenced by the rejected submission in R18.  

**Alternative Explanations:**  
- The order of expansions (`expand_account`, `expand_store`, `expand_period`) may not be strictly sequential, but the critical dependency here is ensuring `period_expanded` is available before publication.  
- The `inspect` tool could have identified missing outputs (e.g., `period_expanded`) earlier, but the trajectory did not use it post-expansion.  

**Caveat:** This rule is **not universal**—it applies only to deliverables explicitly requiring `period_expanded`. A single failure (R18) does not establish a "never" rule for other contexts.
