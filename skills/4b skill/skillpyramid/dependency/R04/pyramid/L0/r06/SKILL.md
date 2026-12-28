---
name: dependency-r04-r06
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The sequence of tools `index_accounts`, `load_dictionary`, and `map_lines` followed by `publish` reliably generates the required output `mapped_rows` for the "Reporting-line detail" work order when the initial outputs `account_expanded`, `period_expanded`, and `store_expanded` are available.  

**Observations:**  
- **Confirmed Rule:** `map_lines` produces `mapped_rows` (required output) when preceded by `index_accounts` (to build the account index) and `load_dictionary` (to attach the account dictionary).  
- **Evidence-Ruled-Out Possibility:** Using `aggregate` or `expand_account/period/store` prior to `map_lines` is unnecessary here, as the trajectory successfully skips these steps without violating constraints.  
- **Untested Possibility:** Alternative tool orders (e.g., `load_dictionary` before `index_accounts`) might also work, but the trajectory’s success does not confirm or deny this.  
- **Alternative Explanation:** The success of `publish` depends on `mapped_rows` being present, which is guaranteed by the correct application of `map_lines` after the prerequisite tools.  

**Applicability:**  
This skill applies to work orders requiring mapping source accounts to reporting lines, provided the initial expanded groups (`account_expanded`, etc.) are available and the dictionary is loaded.  

**Trajectory ID:** `R06`  
**Key Steps:**  
- `index_accounts` → `load_dictionary` → `map_lines` → `publish` (4 calls, 7 work units used).  
- Terminal success (`task_success`: true, `correct_submission`: true).
