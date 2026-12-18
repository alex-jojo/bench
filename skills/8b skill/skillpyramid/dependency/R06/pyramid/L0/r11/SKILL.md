---
name: dependency-r06-r11
description: |
  Provisional Skill: Period Expansion Prerequisites
---

### Provisional Skill: Period Expansion Prerequisites  
**Rule**: The `expand_period` tool must be applied only after ensuring the worksheet contains the necessary structured data (e.g., dictionary and account index) and that the period group is explicitly exposed.  
**Applicability**: Valid when the worksheet lacks period-specific data or when prior expansions (e.g., account or store) are required to unlock period group access.  
**Unresolved Cases**:  
- **Failed Expansion**: Trajectory R11 shows `expand_period` failed when called early, suggesting missing prerequisites (e.g., unexposed period group or incomplete data).  
- **Alternative Path**: Could `expand_account` or `expand_store` precede `expand_period` to unlock period data? The evidence does not confirm this, but the failure rules out direct `expand_period` use without prior steps.  
**Observations**:  
- **Ruled Out**: `expand_period` cannot be applied to the base worksheet alone (initially_missing_outputs included `period_expanded`).  
- **Supported**: Loading the dictionary (`load_dictionary`) and indexing accounts (`index_accounts`) are prerequisites for period expansion, as they populate necessary metadata.  
**Note**: A single failure (R11) does not establish a universal rule, but it highlights the necessity of structured data before period expansion.
