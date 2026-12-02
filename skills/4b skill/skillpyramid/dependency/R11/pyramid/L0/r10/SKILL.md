---
name: dependency-r11-r10
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates that expanding the store group (`expand_store`), indexing accounts (`index_accounts`), expanding the period group (`expand_period`), and mapping lines (`map_lines`) in sequence suffices to produce the required output `mapped_rows` for the "Reporting-line detail" work order. This sequence avoids the need for `expand_account` and directly achieves the deliverable via `map_lines`, validated by successful publication (`publish`).  

**Observations Establish:**  
- **Confirmed Rule:** `map_lines` produces `mapped_rows` when preceded by `index_accounts`, `expand_store`, and `expand_period`.  
- **Applicability:** The required output (`mapped_rows`) is achieved in 5 calls (minimum total calls: 5), with no irreversible failures.  

**Untested Possibility vs. Ruled Out:**  
- **Untested:** Whether `expand_account` is required for `map_lines` (not used in this trajectory).  
- **Ruled Out:** `expand_account` is unnecessary here, as `map_lines` succeeds without it, per the terminal success.  

**Alternative Explanations:**  
- The order of `expand_store` before `index_accounts` might not be strictly required, but the trajectory’s sequence is valid.  
- The absence of `expand_account` does not invalidate the result, as the required output is achieved via `map_lines` with available inputs.  

**Trajectory ID:** `R10`  
**Key Outputs:** `mapped_rows` (published), `store_expanded`, `period_expanded`, `account_index`.
