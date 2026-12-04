---
name: dependency-r10-r06
description: |
  Provisional Skill with Reuse:
---

### Provisional Skill:  
**When the required output is `mapped_rows` and `source_rows` are present with pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`), prioritize loading the dictionary, reusing the shared `index-accounts-for-account-index` operation, and mapping lines in sequence. Publish immediately after `mapped_rows` is generated.**  

#### Observations from Trajectory R06:  
- **Supported Rules**:  
  - `load_dictionary` → `dictionary_attached` (prerequisite for account indexing).  
  - [reuse skill: index-accounts-for-account-index | when: `account_index` required with `source_rows` and `dictionary_attached` | provides: `account_index`].  
  - `map_lines` → `mapped_rows` (directly fulfills the deliverable).  
  - Redundant expansions (e.g., `expand_account`) were unnecessary because `account_expanded` was already in `starting_stock`.  

- **Untested Possibilities**:  
  - Whether `expand_account`/`expand_period`/`expand_store` could be skipped if their expanded states were not explicitly in `starting_stock` (not tested here).  

- **Evidence-Ruled-Out Cases**:  
  - Reapplying `expand_*` tools after `starting_stock` already contains their outputs would void the candidate (per public instructions).  

#### Limitations:  
This rule applies only when `account_expanded`, `period_expanded`, and `store_expanded` are preloaded. A single example cannot confirm if skipping expansions is universally valid. Alternative explanations (e.g., expansions being implicitly required) remain unresolved.  

#### Trajectory Cited:  
- **R06**: Successfully achieved `mapped_rows` via `load_dictionary` → [reuse skill: index-accounts-for-account-index] → `map_lines` → `publish` without redundant expansions.
