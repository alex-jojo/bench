---
name: dependency-r11-r07
description: |
  Sequential Processing for Store Totals with Reused Expansion
---

### Skill: Sequential Processing for Store Totals with Reused Expansion  
**Rule:** To produce `store_totals` for the deliverable, the sequence **`[reuse skill: expand-group-output | when: store_expanded needed | provides: store_expanded]` → `index_accounts` → `map_lines` → `aggregate` → `publish`** is required. This order ensures prerequisite outputs (`account_index`, `mapped_rows`, `store_expanded`) are available before aggregation.  

**Observations:**  
- **Trajectory R07** validates this sequence:  
  - The `expand-group-output` skill first materializes `store_expanded` (if not already present in `starting_stock`).  
  - `index_accounts` (Step 1) creates `account_index`, enabling mapping.  
  - `map_lines` (Step 2) generates `mapped_rows`, linking postings to reporting lines.  
  - `aggregate` (Step 3) produces `store_totals` using grouped keys (period, store).  
  - `publish` (Step 4) submits the completed worksheet.  
- All steps succeeded without voiding the candidate, confirming the sequence is valid.  

**Unresolved Cases:**  
- **Alternative orderings** (e.g., expanding groups before indexing) are untested but likely unnecessary, as `starting_stock` already includes `store_expanded` (or it is materialized via `expand-group-output`).  
- **Missing prerequisites** (e.g., `dictionary_attached`) are ruled out, as the trajectory assumes it is already present.  

**Applicability:** This sequence applies when `starting_stock` includes `source_rows`, `account_expanded`, `period_expanded`, and `dictionary_attached`. It assumes no additional expansions or mappings are required beyond the reused `expand-group-output` step.  

**Caveat:** A single trajectory cannot confirm this is the *only* valid sequence, but it is optimal for the given conditions.
