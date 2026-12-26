---
name: dependency-r05-r09
description: |
  Provisional Skill: Account Index Generation Workflow
---

### Provisional Skill: Account Index Generation Workflow

**Supported Rule:**  
To deliver the `account_index` output, **expand_store** must first be applied to generate `source_rows`, followed by **index_accounts**. This sequence is supported by trajectory **R09**, where `expand_store` (step 2) provided `source_rows`, enabling **index_accounts** (step 3) to produce the required `account_index`. The observation confirms that `source_rows` was a prerequisite for `index_accounts` in this case.

**Applicability:**  
This rule applies when `account_expanded` is already present (as in the starting stock of R09) and `source_rows` is missing. The workflow assumes `account_expanded` is available, as it was in the initial state of the work order.

**Unresolved Cases:**  
- **Untested Possibility:** Could `source_rows` be obtained via methods other than `expand_store`? (e.g., a supplier-provided batch or prior processing step).  
- **Evidence-Ruled-Out Case:** The trajectory confirms that **index_accounts** cannot be applied without `source_rows` (as attempting it before step 2 would have failed).  

**Alternative Explanations Preserved:**  
Other pathways to `source_rows` (e.g., pre-existing worksheet data) are not excluded by this evidence. The rule is provisional and context-dependent on the initial availability of `account_expanded`.
