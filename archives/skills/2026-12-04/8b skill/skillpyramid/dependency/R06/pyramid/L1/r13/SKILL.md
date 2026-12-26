---
name: dependency-r06-r13
description: |
  Avoid direct store expansion in this context
---

### Avoid Direct Store Expansion in This Context

**Observations:**  
In trajectory R13, attempting to expand the store group (`expand_store`) resulted in an irreversible failure (`candidate_void`), ruling out its use for achieving the required output `store_expanded`. The task failed to meet the deliverable despite prior successful steps like `expand_account`.  

**Rules Established:**  
- **`expand_store` is invalid here**: The operation directly voids the candidate, indicating a prerequisite is missing or the store group is already expanded.  
- **No alternative steps explored**: The trajectory did not attempt tools like `index_accounts` or `map_lines` to indirectly achieve `store_expanded`, leaving unresolved possibilities.  

**Untested Possibilities:**  
- The store group might require prior indexing (`index_accounts`) or dictionary loading (`load_dictionary`) to expand.  
- Other tools (e.g., `aggregate`, `map_lines`) might indirectly contribute to the deliverable, but their relevance is unconfirmed.  

**Unruled Cases:**  
- If `expand_store` fails due to missing prerequisites, completing `index_accounts` or `load_dictionary` might enable it.  
- The failure could stem from an untested dependency chain, such as requiring `period_expanded` before `store_expanded`.  

**Applicability:**  
This skill applies to workflows requiring `store_expanded` where `expand_store` fails, but not to cases where the store group is already expanded or prerequisites are met.  

**Citation:** Trajectory R13 (step 4) confirms `expand_store` leads to a void, invalidating its use in this instance.

[reuse skill: direct-group-expansion | when: store expansion needed | provides: safe group expansion]
