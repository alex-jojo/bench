---
name: dependency-r07-r13
description: |
  Provisional Skill: Store Expansion Requires Account Expansion
---

### Provisional Skill: Store Expansion Requires Account Expansion

**Supported Rules:**  
1. **Dependency Rule:** Expanding the store (`expand_store`) requires prior expansion of the account group (`expand_account`).  
   - **Applicability:** This rule applies when the `store_expanded` output is needed as a deliverable.  
   - **Evidence:** In trajectory R13, attempting `expand_store` after only `expand_period` resulted in a candidate void, indicating a missing prerequisite.  

2. **Order of Operations:**  
   - Expand the account group (`expand_account`) before expanding the store group (`expand_store`).  
   - Expand the period group (`expand_period`) as a separate step, but it is not sufficient on its own.  

**Unresolved Cases:**  
- The trajectory does not confirm whether other prerequisites (e.g., `load_dictionary`, `index_accounts`, or `map_lines`) are required for `expand_store`.  
- The failure could also depend on the state of the worksheet (e.g., missing `source_rows` or unprocessed mappings).  

**Caveats:**  
- A single failure (R13) does not establish a universal rule. For example, `expand_store` might succeed if `account_expanded` is already present, but this case lacked it.  
- Alternative explanations (e.g., insufficient work units, incorrect tool arguments) are not ruled out but are less likely given the observed void.  

**Citation:** Trajectory R13 (step 4) rules out `expand_store` without `account_expanded`, while step 2 confirms `expand_period` succeeds independently.
