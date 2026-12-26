---
name: dependency-r01-r07
description: |
  Provisional Skill: **Dictionary-Driven Mapping to Aggregation**
---

### Provisional Skill: **Dictionary-Driven Mapping to Aggregation**

**Supported Rules**  
- **Sequence Dependency**: To produce `store_totals`, first load the account dictionary (`load_dictionary`), then map source rows to reporting lines (`map_lines`), and finally aggregate by grouping keys (`aggregate`). This sequence ensures prerequisites (e.g., dictionary attachment, mapped rows) are met before aggregation.  
- **Prerequisite Validation**: The trajectory confirms that `map_lines` requires `dictionary_attached` (loaded via `load_dictionary`), and `aggregate` depends on `mapped_rows`. Skipping these steps voids the candidate.  

**Applicability**  
- **When**: The deliverable requires `store_totals` and the starting stock lacks `dictionary_attached` or `mapped_rows`.  
- **Observations**: In trajectory **R07**, the successful path used `load_dictionary` → `map_lines` → `aggregate` → `publish` with no redundant steps.  

**Unresolved Cases**  
- **Untested Alternatives**: Could `index_accounts` replace `load_dictionary` if the supplier’s batch already links accounts to keys? (Not tested here; `index_accounts` was unused in R07.)  
- **Conditional Dependencies**: If starting stock included `mapped_rows` or `dictionary_attached`, the sequence might be shortened.  

**Evidence-Ruled-Out Possibilities**  
- **Skipping `load_dictionary`**: The trajectory shows that without `dictionary_attached`, `map_lines` fails (as seen in the initial missing outputs).  

**Note**: A single trajectory (e.g., R07) does not confirm universal rules. For example, if `expand_store` or `expand_period` were required, they would appear in the starting stock or steps. Here, they were pre-provided, so unused.
