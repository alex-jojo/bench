---
name: dependency-r03-r16
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Mapping Lines Requires Account Index and Dictionary**  
- **Established Conditions**:  
  - `load_dictionary` was successfully applied (produced `dictionary_attached`).  
  - `expand_period` was applied (produced `period_expanded`).  
  - `map_lines` failed with `candidate_void` (irreversible failure), ending the work order.  

- **Tested Possibility**:  
  - `map_lines` could not proceed after `load_dictionary`, indicating a missing prerequisite (e.g., `account_index` not built).  

- **Untested Possibility**:  
  - Could `map_lines` succeed without `account_index`? Evidence rules this out, as the tool requires it (per `index_accounts` as a prerequisite for mapping).  

- **Alternative Explanations**:  
  - `map_lines` failure might stem from unmet dependencies (e.g., `source_rows` or `account_expanded` not fully resolved).  
  - The `account_index` was not explicitly built, though it was listed as a required output in the initial state.  

**Key Rule**:  
`map_lines` requires `account_index` and `dictionary_attached` to be present. Failure to build `account_index` (or other prerequisites) invalidates the mapping step, even if `dictionary_attached` is available.  

**Trajectory ID**: R16  
**Observation**: Step 4 (`map_lines`) caused irreversible failure, ending the work order.
