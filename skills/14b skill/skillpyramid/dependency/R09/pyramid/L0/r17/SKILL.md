---
name: dependency-r09-r17
description: |
  Provisional Skill:
---

### Provisional Skill:  
**"Before applying `aggregate` to produce `store_totals`, ensure `map_lines` has been executed to generate `mapped_rows` as a prerequisite."**

---

#### Observations from Trajectory R17:  
1. **Failed Aggregation**: The attempt to use `aggregate` (step 4) voided the candidate because `mapped_rows` (the input required for aggregation) was not present in `available_outputs`.  
2. **Missing Dependency**: The `map_lines` tool, which produces `mapped_rows`, was never invoked. The trajectory only included `load_dictionary` and `inspect`, which do not contribute to the required `mapped_rows` output.  
3. **Irreversible Failure**: Applying `aggregate` without its prerequisite triggered a terminal failure, ending the order.  

---

#### Untested vs. Ruled-Out Possibilities:  
- **Untested**: Whether other operations (e.g., `expand_store`, `index_accounts`) could have indirectly enabled `aggregate` by preparing prerequisites.  
- **Ruled Out**: The assumption that `aggregate` could proceed without `mapped_rows` is invalid, as the tool’s description explicitly requires grouping keys derived from mapped data.  

---

#### Applicability and Alternatives:  
- This rule applies to workflows requiring `store_totals` via `aggregate`.  
- Alternative paths (e.g., reusing existing `mapped_rows` from `starting_stock`) were not tested here but could bypass the need for `map_lines` if preloaded.  

**Cited Trajectory**: R17 (step 4 failure).
