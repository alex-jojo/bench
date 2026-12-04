---
name: dependency-r05-r20
description: |
  Provisional Skill: Store Expansion for Source Rows
---

### Provisional Skill: Store Expansion for Source Rows

**Established Observations:**  
- Expanding the store group (`expand_store`) is necessary to unlock `source_rows` (Trajectory R20, Step 3). This output is critical for fulfilling the deliverable of "one original posting per row with its period, store, source account, and signed amount."  
- The presence of `source_rows` alone does not guarantee publication success, as the final submission in R20 failed despite its availability (Terminal Outcome: `correct_submission`: false).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:**  
  - The `map_lines` and `aggregate` steps (Steps 4–5) are not strictly required for the deliverable, as the target explicitly requests `source_rows`, not `mapped_rows` or `store_totals`. Their execution may have consumed unnecessary work units.  
  - The `load_dictionary` step (Step 1) is unrelated to the deliverable, as the task does not require dictionary attachment for publication.  

- **Untested Possibilities:**  
  - The failure to publish might stem from incomplete or incorrectly formatted `source_rows` (e.g., missing period/store data), even though the expansion step made them available.  
  - Additional prerequisites (e.g., `account_index` or `period_expanded`) might implicitly affect the validity of `source_rows`, though they were present in the worksheet.  

**Alternative Explanations:**  
- The deliverable might require both `source_rows` and `mapped_rows` (as `map_lines` produces), even though the task description does not explicitly state this.  
- The publication rejection could be due to a missing resource (e.g., insufficient work units or unmet legal constraints), though the terminal state does not clarify this.  

**Applicability:**  
This skill applies to tasks where `source_rows` is the required output. However, it does not confirm whether post-expansion validation (e.g., data completeness) or additional processing steps are needed for successful publication.  

**Citations:**  
- Trajectory R20: `expand_store` → `source_rows` becomes available (Step 3).  
- Terminal Outcome: `correct_submission`: false despite `source_rows` being present.
