---
name: dependency-r12-r17
description: |
  Provisional Skill: Map Lines Before Aggregation
---

### Provisional Skill: Map Lines Before Aggregation

**Supported Rules**  
- **Observation**: The trajectory shows that attempting `aggregate` before `map_lines` results in a voided candidate (step 4). This confirms that `aggregate` depends on `mapped_rows`, which is not produced until `map_lines` is applied.  
- **Applicability**: To achieve the required output `mapped_rows`, `map_lines` must be executed *before* any aggregation. The starting_stock includes `source_rows`, but `mapped_rows` is explicitly missing, necessitating `map_lines`.  

**Untested Possibility**  
- **Alternative**: The trajectory does not test whether `map_lines` alone (without prior dictionary loading or expansion) would suffice. However, the failure of `aggregate` after `load_dictionary` (step 4) suggests that `map_lines` is the critical missing step.  

**Unresolved Cases**  
- **Dependency Conflicts**: The role of `account_index` and `dictionary_attached` in enabling `map_lines` is unverified. While `load_dictionary` was performed (step 2), it is unclear if this alone satisfies prerequisites for `map_lines`.  
- **Resource Constraints**: The trajectory used 4 calls but failed; the minimum required is 3. This implies that optimizing the order of `inspect`, `load_dictionary`, and `map_lines` could reduce calls, but this remains untested.  

**Cited Evidence**  
- Trajectory R17: `aggregate` failed after `load_dictionary` (step 4), confirming that `mapped_rows` (from `map_lines`) is a prerequisite for aggregation.  
- Initial missing outputs: `mapped_rows` was required but never produced.  

**Conclusion**  
The skill requires applying `map_lines` to assign reporting lines to `source_rows` before attempting aggregation. The evidence rules out aggregation without mapping but leaves open whether `load_dictionary` is strictly necessary for `map_lines`.
