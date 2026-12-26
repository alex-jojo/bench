---
name: dependency-r05-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that the `aggregate` tool is inappropriate for the "Reporting-line detail" task, as its output (`store_totals`) does not align with the required deliverable (`mapped_rows`). The evidence rules out using `aggregate` because the task demands assigning reporting lines (via `map_lines`), not aggregating totals.  

**Observed Conditions:**  
- Loading the dictionary (`dictionary_attached`) was successful (step 2).  
- Attempting `aggregate` (step 4) failed, voiding the candidate and ending the order.  
- The required output (`mapped_rows`) was never achieved, as `map_lines` was not executed.  

**Untested Possibility vs. Evidence:**  
- **Tested:** `aggregate` was explicitly applied, leading to failure.  
- **Rules Out:** `aggregate` cannot produce `mapped_rows`; the task requires `map_lines` (produces `mapped_rows`).  

**Alternative Explanation:**  
The failure may stem from missing prerequisites for `map_lines` (e.g., unprocessed `source_rows` or unexpanded groups), but the trajectory does not confirm this. The error is more directly attributable to misusing `aggregate` instead of the correct tool.  

**Applicability:**  
Use `map_lines` to assign reporting lines, not `aggregate`, when the required output is `mapped_rows`.
