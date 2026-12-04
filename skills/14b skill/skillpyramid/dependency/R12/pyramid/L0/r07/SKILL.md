---
name: dependency-r12-r07
description: |
  Provisional Skill: **Dictionary-Driven Aggregation Workflow**
---

### Provisional Skill: **Dictionary-Driven Aggregation Workflow**

**Supported Rules**  
- **When** the deliverable requires `store_totals` and `mapped_rows` is missing, **then** `load_dictionary` → `map_lines` → `aggregate` → `publish` is a valid sequence.  
  - *Observations from trajectory R07*: The workflow succeeded with this sequence, using preloaded `account_expanded`, `period_expanded`, and `store_expanded` (no expansions needed).  
- **If** `dictionary_attached` is absent, `map_lines` cannot proceed.  
  - *Evidence*: `load_dictionary` was required before `map_lines` in R07.  

**Applicability**  
- This rule applies when:  
  - `starting_stock` includes `source_rows` and grouping keys (e.g., `account_expanded`, `period_expanded`, `store_expanded`).  
  - The account dictionary is not preloaded.  
- **Not applicable** if `dictionary_attached` is already present or expansions are required (e.g., if `account_expanded` is missing).  

**Untested Possibilities**  
- Could `expand_account`/`expand_period`/`expand_store` be skipped if their outputs are already in `starting_stock`?  
  - *Evidence rules out*: In R07, expansions were unnecessary because they were preloaded.  
- Could `index_accounts` or `inspect` be used to bypass `load_dictionary`?  
  - *Unresolved*: Not tested here; `index_accounts` was not called, and `inspect` was unused.  

**Alternative Explanations**  
- The success in R07 might depend on the preloaded `account_index` and `source_rows` (not explicitly tested).  
- Other sequences (e.g., `inspect` → `load_dictionary`) might also work but were not explored.  

**Caveat**  
A single trajectory cannot confirm this is the *only* valid path. For example, if `dictionary_attached` were already present, `load_dictionary` could be skipped.
