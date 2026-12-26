---
name: dependency-r04-r15
description: |
  Provisional Skill: Mapping Prerequisites
---

### Provisional Skill: Mapping Prerequisites

**Supported Rule:**  
The `map_lines` operation requires the presence of `source_rows` in the available outputs. If `source_rows` are missing, applying `map_lines` will void the candidate and end the order.  

**Applicability:**  
In trajectory **R15**, the attempt to call `map_lines` failed because `source_rows` were not present in the available outputs (observed in step 4). The available outputs at that point included `account_expanded`, `account_index`, `base_worksheet`, `dictionary_attached`, and `store_expanded`, but not `source_rows`. This directly triggered the irreversible failure.  

**Untested Possibility vs. Evidence-Ruled-Out Case:**  
- **Untested:** Whether expanding a group (e.g., `expand_period`) or another tool could generate `source_rows` was not explored in this trajectory.  
- **Ruled Out:** The use of `map_lines` without `source_rows` is explicitly invalid, as confirmed by the terminal outcome where the operation voided the candidate.  

**Unresolved Cases:**  
The trajectory does not clarify if `source_rows` could be generated via an expansion step (e.g., `expand_account`, `expand_store`, or `expand_period`) or if they are a prerequisite input. This requires further testing.  

**Observation Cited:**  
Step 4 of R15: `map_lines` failed due to missing `source_rows`, as evidenced by the `candidate_void` status and the absence of `source_rows` in the available outputs.
