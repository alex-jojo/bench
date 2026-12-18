---
name: dependency-r03-r07
description: |
  Sequential Processing for Store Totals with Group Expansion
---

### Sequential Processing for Store Totals with Group Expansion  
**Purpose**  
Deliver `store_totals` by sequentially executing `index_accounts`, `map_lines`, and `aggregate` after expanding required groups via `expand-group`.  

**When to Use**  
Use this skill when you need to generate store totals with sequential processing, requiring group expansion (store, account, or period) as a prerequisite. It is applicable when `starting_stock` includes `source_rows`, `dictionary_attached`, and expanded groups.  

**Inputs / Expected Context**  
- The worksheet must contain `source_rows`, `dictionary_attached`, and any required preconditions for group expansion.  
- The group to expand (store, account, or period) must be specified implicitly via the workflow.  

**Workflow**  
1. [reuse skill: expand-group | when: expand groups | provides: expanded groups]  
2. Execute `index_accounts` to create `account_index`.  
3. Run `map_lines` to produce `mapped_rows`.  
4. Apply `aggregate` to generate `store_totals`.  
5. `publish` the worksheet once all required outputs are available.  

**Verification**  
Check that `store_expanded`, `account_expanded`, and `period_expanded` are present in `available_outputs` before proceeding to `index_accounts`. Confirm `store_totals` is generated and published.  

**Constraints / Guardrails**  
- This skill assumes group expansion is required and cannot handle workflows without it.  
- Reordering expansion or skipping steps (e.g., skipping `map_lines`) will fail.  
- Only valid for store-level aggregation; other groupings require separate workflows.  

**Output**  
The final `store_totals` output is published, with all intermediate expanded groups and processed rows available in the worksheet.
