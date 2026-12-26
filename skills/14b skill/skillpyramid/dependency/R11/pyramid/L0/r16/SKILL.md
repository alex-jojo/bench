---
name: dependency-r11-r16
description: |
  Provisional Skill:
---

### Provisional Skill:  
**When preparing to map lines, ensure the account index is built first.**  

#### Observations:  
- In trajectory **R16**, the attempt to `map_lines` failed after `load_dictionary` and `expand_period`, but **`index_accounts`** (which produces `account_index`) was never called. This suggests that `map_lines` may require prerequisites like `account_index` (not explicitly stated in tool descriptions but implied by the failure).  
- The terminal outcome indicates that the order ended due to `map_lines` voiding the candidate, even though `source_rows` and `dictionary_attached` were present.  

#### Untested Possibility vs. Ruled-Out Case:  
- **Untested possibility**: `map_lines` might succeed if `index_accounts` is performed before it (since `account_index` could link accounts to reporting lines).  
- **Ruled-out case**: The current trajectory confirms that `map_lines` cannot proceed without resolving dependencies (e.g., missing `account_index` or incomplete expansions).  

#### Notes:  
- A single example cannot establish an "always" rule, but this trajectory highlights a potential dependency between `index_accounts` and `map_lines`.  
- Alternative explanations (e.g., missing `period_expanded` or resource exhaustion) are not fully ruled out but are less directly supported by the observations.  

#### Applicability:  
This skill applies to tasks requiring `mapped_rows` or `store_totals`, where `map_lines` or `aggregate` are involved.
