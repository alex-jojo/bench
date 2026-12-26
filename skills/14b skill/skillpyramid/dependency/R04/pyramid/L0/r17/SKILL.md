---
name: dependency-r04-r17
description: |
  Provisional Skill: Mapping Precedence for Aggregation
---

### Provisional Skill: Mapping Precedence for Aggregation

**Supported Rule**:  
To deliver reporting-line detail (targeting `mapped_rows`), **`map_lines` must be executed before any aggregation**. The trajectory confirms this: attempting `aggregate` without prior `map_lines` (which produces `mapped_rows`) caused irreversible failure (step 4). This aligns with the tool dependency chain:  
- `map_lines` → `mapped_rows` (required input for `aggregate`).  

**Applicability**:  
- If `mapped_rows` is missing, `aggregate` cannot proceed.  
- The trajectory’s failure stemmed from applying `aggregate` prematurely, violating the prerequisite dependency.  

**Unresolved Cases**:  
- Alternative paths (e.g., reordering operations, using `inspect` to confirm prerequisites) were not tested.  
- The necessity of `load_dictionary` (step 2) for `map_lines` remains unverified, as the trajectory did not attempt `map_lines` after loading the dictionary.  

**Observations from R17**:  
- `aggregate` failed because `mapped_rows` was absent (terminal state: `candidate_voided: true`).  
- `map_lines` was never invoked, despite being the only tool producing `mapped_rows`.  
- `load_dictionary` succeeded but did not directly contribute to the failed outcome.  

**Key Takeaway**:  
Aggregation depends on prior mapping. Future tasks must verify `mapped_rows` existence before invoking `aggregate`.
