---
name: dependency-r04-r16
description: |
  Provisional Skill: **Attach the account dictionary before mapping lines**
---

### Provisional Skill: **Attach the account dictionary before mapping lines**  
**Observations**:  
- In trajectory R16, calling `map_lines` without prior `load_dictionary` caused irreversible failure (`candidate_void`).  
- The `load_dictionary` tool produces `dictionary_attached`, which is not explicitly listed as a prerequisite for `map_lines` in the tool descriptions.  
- The available outputs after `index_accounts` included `source_rows` (a prerequisite for `map_lines`), but the failure suggests an untested dependency on `dictionary_attached`.  

**Supported Rules**:  
- **Necessity of `load_dictionary`**: The evidence rules out proceeding to `map_lines` without attaching the dictionary.  
- **Ordering**: `load_dictionary` must precede `map_lines` to avoid voiding the candidate.  

**Unresolved Cases**:  
- Whether `dictionary_attached` is a general prerequisite for `map_lines` or specific to this instance.  
- Whether other operations (e.g., `aggregate`) might also depend on the dictionary.  

**Alternative Explanations**:  
- The failure could stem from missing `period_expanded` or `store_expanded`, but these were present in available outputs.  
- The tool descriptions do not explicitly link `map_lines` to `dictionary_attached`, so this dependency is inferred from the failure.  

**Applicability**:  
- Apply `load_dictionary` before `map_lines` in workflows requiring reporting line assignments.  
- Verify all prerequisites (including inferred ones) before invoking tools.  
- [reuse skill: expand-group-for-output-materialization | when: deliverable explicitly targets group-expanded output | provides: direct generation of store/account/period-expanded output]  

**Cited Trajectory**:  
- R16: `map_lines` failed after `index_accounts` but before `load_dictionary`, leading to `candidate_void`.
