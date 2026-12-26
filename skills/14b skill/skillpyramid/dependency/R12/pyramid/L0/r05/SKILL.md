---
name: dependency-r12-r05
description: |
  Provisional Skill: *Map Lines After Dictionary Load and Period Expansion*
---

### Provisional Skill: *Map Lines After Dictionary Load and Period Expansion*

**Supported Rule**:  
When the deliverable requires `mapped_rows` and `source_rows` are exposed via `expand_period`, the sequence **load_dictionary → expand_period → map_lines → publish** completes the task in 4 calls (minimum required). This leverages pre-existing `account_index` and avoids redundant expansions (e.g., `expand_account`/`expand_store` were unnecessary here).

**Applicability**:  
- **Prerequisites**:  
  - `dictionary_attached` (via `load_dictionary`) must precede `map_lines` if not already in `starting_stock`.  
  - `source_rows` must be exposed by expanding a group (here, `expand_period` sufficed).  
- **Output Dependency**: `map_lines` directly produces `mapped_rows`, satisfying the deliverable.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_account` or `expand_store` also expose `source_rows` in other scenarios? (Not ruled out here; this trajectory only tested `expand_period`).  
- **Alternative Paths**: If `source_rows` are already present in `starting_stock`, `load_dictionary` and `map_lines` might suffice without expansion.  

**Evidence from Trajectory R05**:  
- `load_dictionary` (step 1) ensured dictionary attachment.  
- `expand_period` (step 2) revealed `source_rows`, enabling `map_lines` (step 3) to generate `mapped_rows`.  
- `publish` (step 4) succeeded with no further steps needed.  

**Caution**: A single example cannot confirm that `expand_period` is universally required for `source_rows` or that other expansions are redundant.
