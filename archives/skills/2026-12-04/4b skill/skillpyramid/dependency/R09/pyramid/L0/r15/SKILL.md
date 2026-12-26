---
name: dependency-r09-r15
description: |
  Provisional Skill:
---

### Provisional Skill:  
**"map_lines" requires "source_rows" to be present in available_outputs for successful execution.**  

---

### Observed Conditions:  
- The trajectory ended with a failure after attempting `map_lines`, which resulted in a "candidate_void" (irreversible failure).  
- At the time of the failure, `source_rows` was **not** in the available_outputs list (only `account_index`, `base_worksheet`, `dictionary_attached`, `period_expanded`, and `store_expanded` were present).  
- The required output `store_totals` was not generated, as `aggregate` was never called.  

---

### Distinguished Possibilities:  
- **Ruled Out**: The failure to execute `map_lines` is **not** due to a missing prerequisite beyond `source_rows`. The tool's description explicitly states it assigns reporting lines to "original postings," implying `source_rows` (original data) is a prerequisite.  
- **Untested**: Whether `source_rows` can be derived from `base_worksheet` via an unmentioned tool (e.g., a hidden mapping step) remains unexplored. The trajectory did not attempt to generate `source_rows` explicitly.  

---

### Alternative Explanations:  
- The failure could also stem from a misalignment between the tool's expected input and the worksheet's state, but the absence of `source_rows` in available_outputs directly rules out its presence.  
- The order might have required `aggregate` to be called first to generate `store_totals`, but the trajectory prioritized `map_lines` before this step, leading to an incomplete workflow.  

---

### Supported Rules:  
1. **Prerequisite Check**: `map_lines` cannot execute without `source_rows` in available_outputs.  
2. **Single-Use Processing**: Applying a tool (e.g., `map_lines`) after its prerequisites are unmet voids the candidate and ends the order.  
3. **Resource Constraints**: The failure occurred despite sufficient work units (7 initially, 5 remaining at failure), indicating the issue was not resource-related.  

---

### Unresolved Cases:  
- Whether `source_rows` can be generated from `base_worksheet` without explicit tooling (e.g., via a hidden `map_lines` or `aggregate` step).  
- The necessity of calling `aggregate` before `map_lines` to ensure `store_totals` is available for publication.  

---

### Trajectory ID: R15  
**Key Observation**: The failure to execute `map_lines` was directly tied to the absence of `source_rows`, confirming the tool's dependency on this output.
