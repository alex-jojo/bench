---
name: dependency-r08-r03
description: |
  Provisional Skill: Store Group Expansion for Key Materialization
---

### Provisional Skill: Store Group Expansion for Key Materialization

**Supported Rule**:  
When the required deliverable is `store_expanded` (e.g., "store key materialized on its records"), expanding the store group via `expand_store` directly achieves the target output. This was confirmed in trajectory **R03**, where `expand_store` produced `store_expanded` in Step 3, enabling successful publication in Step 4.

**Applicability**:  
This rule applies when the worksheet lacks `store_expanded` and no prior processing has voided the candidate. The trajectory shows that expanding the store group is a valid path to meet the deliverable without requiring intermediate steps like aggregation or mapping.

**Unresolved Cases**:  
- **Untested Possibilities**: Could other operations (e.g., `aggregate` or `map_lines`) also produce `store_expanded` under different conditions?  
- **Evidence-Ruled-Out Cases**: The trajectory does not require `aggregate` or `map_lines` to fulfill the deliverable, suggesting they are unnecessary here. However, this does not rule out scenarios where they might be required for different deliverables or data configurations.

**Alternative Explanations**:  
The success in R03 might depend on the initial worksheet state (e.g., `source_rows` already present). If `source_rows` were missing, `expand_store` might fail, requiring prior expansions or data preparation. No such failure was observed here.  

**Cited Evidence**:  
- Trajectory **R03** Steps 3–4: `expand_store` → `store_expanded` → `publish` (accepted).  
- Observations confirm `store_expanded` was the final required output, with no conflicting operations applied.
