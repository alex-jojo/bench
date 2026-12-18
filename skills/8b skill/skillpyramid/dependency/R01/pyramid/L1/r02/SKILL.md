---
name: dependency-r01-r02
description: |
  Provisional Skill: Direct Store Expansion for Handoff via Reuse
---

### Provisional Skill: Direct Store Expansion for Handoff via Reuse

**Supported Rule:**  
If the required output is `store_expanded` and the worksheet already contains `base_worksheet` and `account_index`, reuse `[reuse skill: expand-group | when: store_expanded required | provides: group expansion for store]` to expand the store group, then publish. This bypasses intermediate steps like period expansion or mapping, as the required grouping is already materialized through `store_expanded`.

**Applicability:**  
Valid in cases where the target deliverable explicitly requires `store_expanded` and no additional grouping (e.g., period or account) is needed. The example trajectory (R02) confirms this path works when `store_expanded` is achievable without dependent operations like `map_lines` or `aggregate`.

**Unresolved Cases:**  
- **Untested Possibility:** If the worksheet lacks `account_index`, expanding the store might fail due to missing prerequisites.  
- **Evidence Rules Out:** The trajectory shows `account_index` was present, so no need for `index_accounts` or `load_dictionary` in this case.  

**Alternative Explanations:**  
- The order of expanding `period_expanded` before `store_expanded` might not affect success but was included in the tool order.  
- The absence of `mapped_rows` or `store_totals` suggests the deliverable does not require aggregation or mapping, aligning with the direct expansion approach.  

**Caveat:** This rule is provisional and applies only to scenarios matching the observed conditions. A single example cannot confirm universal validity.
