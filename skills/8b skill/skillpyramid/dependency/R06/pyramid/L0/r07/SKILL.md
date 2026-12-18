---
name: dependency-r06-r07
description: |
  Provisional Skill: Sequential Processing for Store Totals
---

### Provisional Skill: Sequential Processing for Store Totals

**Supported Rule**:  
To produce `store_totals` for the deliverable "Deliver one signed total per period, store and reporting line," the following sequence is required:  
1. **Index accounts** (`index_accounts`) to create `account_index`.  
2. **Map lines** (`map_lines`) to generate `mapped_rows`.  
3. **Aggregate** (`aggregate`) using the mapped data to derive `store_totals`.  
4. **Publish** (`publish`) the final worksheet once all prerequisites are met.  

**Applicability**:  
This sequence is valid when the starting_stock includes `source_rows`, `dictionary_attached`, and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). The `aggregate` tool depends on both `account_index` and `mapped_rows` being available.  

**Unresolved Cases**:  
- **Alternative Order**: If `map_lines` were performed before `index_accounts`, the `aggregate` step would fail due to missing `account_index`. This trajectory rules out such an order.  
- **Missing Prerequisites**: If any step’s output (e.g., `account_index`) is absent, `aggregate` cannot proceed, and publication fails.  

**Evidence**:  
Trajectory `R07` demonstrates success with this sequence, achieving the target in 4 calls. Deviating from this order (e.g., skipping `index_accounts`) would violate dependencies, as shown by the irreversible failure of invalid steps.  

**Caveat**:  
This rule applies to the specific context of this instance. Other workflows with different starting conditions or deliverables may require variations.
