---
name: dependency-r12-r11
description: |
  Provisional Skill: **Expand Store Group After Mapping**
---

### Provisional Skill: **Expand Store Group After Mapping**

**Supported Rule:**  
To successfully expand a store group (`expand_store`), the worksheet must first have completed the `map_lines` operation, which produces `mapped_rows`. This is inferred from the failure in trajectory **R11**, where `expand_store` was attempted before `map_lines`, leading to an irreversible void. The system likely requires `mapped_rows` as a prerequisite for expanding groups, as mapping prepares the data structure for aggregation or expansion.

**Applicability:**  
- **Required for `expand_store`:** If `mapped_rows` is not present, `expand_store` will fail (as observed in R11).  
- **Order Dependency:** `map_lines` must precede `expand_store` in the workflow to avoid voiding the candidate.  

**Unresolved Cases:**  
- Whether `expand_store` could succeed if `map_lines` is skipped but `source_rows` are otherwise valid (e.g., if mapping is not strictly required). This remains untested in the provided trajectory.  
- Whether other operations (e.g., `index_accounts` or `load_dictionary`) indirectly satisfy prerequisites for `expand_store`.  

**Evidence from R11:**  
- Attempting `expand_store` with available outputs `["account_index", "base_worksheet", "dictionary_attached"]` (but no `mapped_rows`) resulted in a void.  
- The system’s feedback rules out `expand_store` as a valid action in this state, confirming the dependency on `mapped_rows`.  

**Alternative Explanations (Unruled Out):**  
- The failure might also depend on untested conditions, such as missing `source_rows` or incomplete `account_index` data. However, the trajectory does not confirm these as the root cause.  

**Actionable Insight:**  
Always perform `map_lines` before `expand_store` to ensure the worksheet meets the prerequisite state for expanding groups.
