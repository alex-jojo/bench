---
name: dependency-r06-r19
description: |
  Provisional Skill: Index Accounts for Account Index Delivery
---

### Provisional Skill: Index Accounts for Account Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (linking source accounts to supplier record keys), the `index_accounts` tool **must be applied** to generate this output. This is the only tool in the interface that produces `account_index`.

**Applicability**:  
- **Required Output**: `account_index`  
- **Prerequisite**: Availability of `account_expanded` (from starting_stock in this case).  
- **Action**: Call `index_accounts` **before** attempting to publish.  

**Observations from Trajectory R19**:  
- The `account_index` was missing in `available_outputs` at publication attempt.  
- The `index_accounts` tool was never invoked, leading to a rejected publication.  
- The `expand_store` step (producing `source_rows`) is unrelated to generating `account_index`.  

**Untested Possibility**:  
Whether `index_accounts` requires additional prerequisites beyond `account_expanded` (e.g., a dictionary attachment or mapping).  

**Evidence-Ruled-Out Cases**:  
- Using `aggregate`, `map_lines`, or `expand_*` tools to generate `account_index` (none of these produce it).  
- Publishing without `account_index` (explicitly rejected in R19).  

**Alternative Explanations**:  
- The `load_dictionary` tool might be required before `index_accounts`, but this was not tested in R19.  
- The `inspect` step could clarify prerequisites, but the trajectory did not use it for this purpose.  

**Conclusion**:  
To fulfill deliverables requiring `account_index`, prioritize calling `index_accounts` after ensuring `account_expanded` is available. Trajectory R19 confirms that omitting this step results in publication failure.
