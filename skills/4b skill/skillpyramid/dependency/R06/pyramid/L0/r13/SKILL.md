---
name: dependency-r06-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that applying `expand_store` under the recorded conditions results in a candidate void, ending the order. This rules out the possibility of successfully expanding the store group (producing `store_expanded`) without violating constraints.  

**Observed Conditions:**  
- `expand_store` was attempted but caused an irreversible failure (`candidate_voided: true`), terminating the order.  
- The required output `store_expanded` was not achieved, despite the initial availability of `base_worksheet` and `dictionary_attached`.  
- The failure occurred after `expand_account` succeeded, suggesting the issue lies in the store group's state or prerequisites.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Ruled Out:** `expand_store` can be applied without voiding the candidate (e.g., if the store group is exposed or prerequisites are met).  
- **Un-tested:** Whether alternative paths (e.g., using `aggregate` or `map_lines` directly) could achieve `store_expanded` without expanding the store group.  

**Alternative Explanations:**  
- The store group may not be exposed, making `expand_store` invalid.  
- Missing prerequisites (e.g., `account_index` or `period_expanded`) could prevent successful expansion, though the trajectory does not explicitly confirm this.  

**Applicability:**  
This skill applies to scenarios where `expand_store` is attempted but fails due to unmet conditions, necessitating alternative workflows for `store_expanded`.
