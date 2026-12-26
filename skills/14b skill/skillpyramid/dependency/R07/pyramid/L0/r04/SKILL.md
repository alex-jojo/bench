---
name: dependency-r07-r04
description: |
  Provisional Skill: Direct Indexing for Account Handoff
---

### Provisional Skill: Direct Indexing for Account Handoff

**Supported Rule**:  
When the deliverable requires an `account_index` and the worksheet already includes `dictionary_attached` in starting_stock, applying `index_accounts` directly produces the required output without needing prior expansions (e.g., `expand_account`, `expand_store`). This avoids unnecessary steps like mapping or aggregation.

**Applicability**:  
- **Established by**: Trajectory R04 (steps 2–4). The `index_accounts` tool generated `account_index` immediately, bypassing expansions and mapping. Publication succeeded after this single processing step.  
- **Prerequisites**: `dictionary_attached` must be preloaded (as in starting_stock), and no group expansions are required for the account index operation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: Expansions (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary here. The evidence shows they were omitted without failure.  
- **Untested**: Whether `index_accounts` would require additional prerequisites (e.g., `source_rows`) if `dictionary_attached` were missing or incomplete.  

**Limitations**:  
- This rule applies only to work orders where `dictionary_attached` is already present and the deliverable is strictly `account_index`. Other cases (e.g., needing grouped totals or nested expansions) may require different sequences.  
- A single example cannot confirm this is universally applicable; alternative workflows (e.g., involving expansions) remain plausible in other contexts.  

**Cited Evidence**:  
- Trajectory R04: `index_accounts` produced `account_index` directly, followed by successful publication (step 4). No expansions or mappings were needed.
