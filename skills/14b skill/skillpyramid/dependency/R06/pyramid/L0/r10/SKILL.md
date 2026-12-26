---
name: dependency-r06-r10
description: |
  Provisional Skill: `map_lines` Dependency Chain for Reporting-line Detail
---

### Provisional Skill: `map_lines` Dependency Chain for Reporting-line Detail

**Supported Rule**:  
When the required output is `mapped_rows` (as in "Reporting-line detail" work orders), the necessary processing sequence involves:  
1. Expanding the **period** group (`expand_period`) to unlock time-bound data.  
2. Indexing accounts (`index_accounts`) to link source accounts to supplier records (requires `account_expanded` from starting stock).  
3. Expanding the **store** group (`expand_store`) to expose `source_rows` (prerequisite for `map_lines`).  
4. Applying `map_lines` to assign reporting lines to postings.  

**Applicability**:  
- This chain applies when `starting_stock` includes `account_expanded` and `dictionary_attached`, as seen in trajectory **R10**.  
- The order of expansions (`expand_period` before `expand_store`) may be arbitrary but was effective here.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_store` precede `expand_period`? The evidence does not rule this out.  
- **Alternative Explanations**: The success might depend on `account_index` being generated before `map_lines`, but other dependencies (e.g., `period_expanded`) are not strictly tied to `map_lines` itself.  

**Evidence from R10**:  
- `expand_period` and `expand_store` unlocked prerequisites for `index_accounts` and `map_lines`.  
- `index_accounts` relied on `account_expanded` (already in starting stock).  
- `map_lines` required `source_rows` from `expand_store`.  

**Limitations**:  
A single trajectory cannot confirm that this sequence is universally optimal or required. Other configurations (e.g., reordering expansions) may work but were not tested here.
