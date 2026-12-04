---
name: dependency-r03-r05
description: |
  Provisional Skill: **Index Accounts and Expand Period Before Mapping Lines**
---

### Provisional Skill: **Index Accounts and Expand Period Before Mapping Lines**

**Supported Rules & Observations**  
- **Prerequisite Sequence**:  
  To produce `mapped_rows` (required for the deliverable), the trajectory establishes that **[reuse skill: index-accounts | when: account index needed | provides: account_index]** and **`expand_period`** (to expose `source_rows`) must be completed first. This sequence was validated in trajectory **R05** (steps 1–3), where these actions enabled `map_lines` to succeed.  

- **Applicability**:  
  This rule applies when the worksheet lacks `account_index` or `source_rows` (as in R05’s initial state). Reusing pre-existing outputs (e.g., `account_expanded`, `dictionary_attached`) avoids redundant steps.  

- **Untested Possibilities**:  
  - Whether **`expand_account`** or **`expand_store`** could substitute for `expand_period` in other scenarios (not required here).  
  - Whether **`load_dictionary`** is always prerequisites for `index_accounts` (not explicitly tested in R05).  

- **Evidence-Ruled-Out Cases**:  
  - **Redundant expansions**: `expand_account`/`expand_store` were unnecessary here, as their outputs were already in `starting_stock`.  
  - **Skipping `index_accounts`**: Attempting `map_lines` without it would fail (as `account_index` is a prerequisite for mapping).  

**Unresolved Cases**  
- No evidence confirms if `expand_period` is universally required for `source_rows` (could depend on worksheet structure).  
- No data on whether `load_dictionary` affects `map_lines` outcomes.  

**Trajectory Reference**  
- **R05**: Steps 1–4 confirm the sequence [reuse skill: index-accounts | when: account index needed | provides: account_index] → `expand_period` → `map_lines` → `publish` achieves the deliverable with minimal calls.
