---
name: dependency-r06-r18
description: |
  Provisional Skill: Store Expansion Requirement
---

### Provisional Skill: Store Expansion Requirement  
**Rule:** To satisfy the deliverable `store_expanded`, the `expand_store` tool must be applied **before** publication.  
**Applicability:** This rule applies when the required output explicitly includes `store_expanded` and the worksheet lacks this output prior to publication.  
**Unresolved Cases:** If `store_expanded` is not required, alternative paths (e.g., using `aggregate` or `map_lines`) might suffice, but this trajectory does not test such scenarios.  
**Evidence:** Trajectory R18 failed publication because `store_expanded` was missing, despite completing `expand_account` and `expand_period`. The listed tool order included `expand_store` but did not execute it. This rules out the possibility of achieving the deliverable without explicitly expanding the store group.  

**Alternative Explanations:**  
- The `expand_store` tool might have been skipped due to resource constraints (e.g., work units), but the trajectory allocated 7 work units and used only 5 by step 4, leaving 2 unused.  
- The `publish` tool might have accepted incomplete outputs, but the terminal feedback explicitly rejected the submission due to missing `store_expanded`.  

**Caveat:** This skill is context-specific to the deliverable `store_expanded` and does not generalize to cases where other grouping keys (e.g., `account_expanded`, `period_expanded`) are required.
