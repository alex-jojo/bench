---
name: dependency-r07-r04
description: |
  Provisional Skill: Direct Index Generation with Pre-Attached Dictionary
---

### Provisional Skill: Direct Index Generation with Pre-Attached Dictionary

**Supported Rule:**  
If the `dictionary_attached` output is already present and the `base_worksheet` is available, the `index_accounts` tool can be applied directly to produce the required `account_index` output. This eliminates the need for intermediate expansions (e.g., `expand_account`, `expand_period`, etc.) or mapping steps (e.g., `map_lines`) in this specific configuration.

**Applicability:**  
This rule applies **only** when:  
1. The `dictionary_attached` output is in the `starting_stock` (or generated via `load_dictionary`).  
2. The `base_worksheet` is present as the foundational input.  
3. The deliverable explicitly requires the `account_index` output (e.g., "batch index linking source accounts to supplier record keys").  

**Unresolved Cases:**  
- **Alternative Paths:** If the `dictionary_attached` is not pre-attached, `load_dictionary` would be required first, adding an extra step.  
- **Complex Groupings:** If the deliverable required aggregated totals (`store_totals`) or expanded groups (`store_expanded`), additional tools like `aggregate` or `expand_store` would be necessary.  
- **Mapping Dependencies:** If the deliverable required `mapped_rows` (e.g., linking postings to reporting lines), `map_lines` would need to precede `index_accounts`.  

**Evidence-Based Exclusions:**  
- The trajectory **rules out** the need for `expand_*` tools or `map_lines` in this case, as the `account_index` was directly generated without them.  
- The `inspect` step was used twice to confirm the presence of `account_index` before publication, establishing that the output was valid and complete.  

**Caveat:**  
This rule is **not generalizable** to all scenarios. For example, if the `dictionary_attached` were missing or the deliverable required additional processing (e.g., aggregation or expansion), the workflow would differ.  

**Trajectory Reference:**  
- **ID:** R04  
- **Observation:** The `index_accounts` tool produced the required `account_index` output in a single step, validated by the terminal `task_success` and `publication_accepted` status.
