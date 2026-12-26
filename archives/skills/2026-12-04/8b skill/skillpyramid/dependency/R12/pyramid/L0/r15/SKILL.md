---
name: dependency-r12-r15
description: |
  Provisional Skill: **Ordered Prerequisite Dependency in Financial Processing**
---

### Provisional Skill: **Ordered Prerequisite Dependency in Financial Processing**

**Supported Rules:**  
1. **Load Dictionary First:** Attaching the account dictionary (`load_dictionary`) is a prerequisite for mapping lines (`map_lines`) and must precede it.  
   - *Applicability:* Valid in trajectories where `map_lines` fails without `dictionary_attached`.  
   - *Unresolved:* Requires confirmation if `dictionary_attached` alone is sufficient or if additional steps (e.g., `expand_period`) are needed.  

2. **Aggregate Requires Mapped Rows:** Producing `store_totals` via `aggregate` depends on `mapped_rows`, which is derived from `map_lines`.  
   - *Applicability:* Demonstrated in the failed trajectory (Step 4: `map_lines` voided the candidate).  
   - *Unresolved:* If `source_rows` or `period_expanded` are missing, `map_lines` fails, blocking `aggregate`.  

3. **Voided Candidates Cannot Resume:** Once a tool (e.g., `map_lines`) voids the candidate, the order ends irreversibly.  
   - *Applicability:* Confirmed by `terminal.task_success: false` and `work_order_ended: true` in trajectory R15.  
   - *Unresolved:* No alternative steps exist to recover from a voided candidate.  

**Distinguished Possibilities:**  
- **Tested:** `load_dictionary` is safe and necessary (Step 2 succeeded).  
- **Ruled Out:** Attempting `map_lines` without `source_rows` or `period_expanded` (initially missing) causes failure (Step 4).  

**Preserved Alternatives:**  
- `expand_period` or `expand_account` might resolve missing prerequisites before `map_lines`.  
- `aggregate` could succeed if `mapped_rows` is available, but this trajectory did not attempt it.  

**Citation:** Trajectory R15 (Step 4) demonstrates that missing prerequisites (e.g., `source_rows`) void the candidate, while `load_dictionary` alone is insufficient for final output.
