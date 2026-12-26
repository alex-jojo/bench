---
name: dependency-r08-r11
description: |
  Provisional Skill: Account Expansion Prerequisites
---

### Provisional Skill: Account Expansion Prerequisites

**Observations from Trajectory R11:**  
- Attempting `expand_account` after `index_accounts` and `load_dictionary` resulted in a **candidate_void** (terminal failure).  
- The required output `account_expanded` was not generated, and the order ended prematurely.  
- The `expand_account` tool requires an **exposed account group** (per its description), but this condition was not met despite prior steps.  

**Supported Rule:**  
- `expand_account` **must be applied only when the account group is explicitly exposed** on the worksheet. The steps `index_accounts` and `load_dictionary` do not guarantee exposure of the account group.  

**Untested Possibility:**  
- The account group might become exposed via a different sequence (e.g., via `map_lines` or `aggregate`), but this is not confirmed by the evidence.  

**Evidence-Ruled-Out Case:**  
- The account group was **not exposed** at the time of `expand_account`, rendering the operation invalid.  

**Alternative Explanations Preserved:**  
- The exposure of the account group could depend on untested dependencies (e.g., `source_rows` or `mapped_rows` being present).  

**Actionable Insight:**  
Always verify the exposure of the target group (via inspection or prior steps) before applying expansion tools like `expand_account`.
