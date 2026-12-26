---
name: dependency-r04-r07
description: |
  Sequential Processing for Store Totals with Reuse
---

### Sequential Processing for Store Totals

**Purpose**  
Produce `store_totals` by sequentially applying `load_dictionary`, `map_lines`, and `aggregate`, with a reuse reference to `expand-store` for store grouping.

**When to Use**  
Use this skill when the deliverable requires `store_totals` and the starting_stock includes `base_worksheet`, `account_expanded`, `period_expanded`, and `source_rows`. The `store_expanded` prerequisite must be available via `expand-store` or starting_stock.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `store_expanded` must be available from prior processing (e.g., via `expand-store`).  
- No missing prerequisites beyond the base worksheet and `store_expanded`.

**Workflow**  
1. [reuse skill: expand-store | when: store_expanded is needed | provides: store_expanded]  
2. Execute `load_dictionary` to produce `dictionary_attached`.  
3. Execute `map_lines` to produce `mapped_rows` (requires `dictionary_attached`).  
4. Execute `aggregate` to produce `store_totals` (requires `mapped_rows`).  
5. Execute `publish` to submit the deliverable once `store_totals` is available.  

**Verification**  
Confirm `store_expanded` is available from `starting_stock` or via reuse. Validate `dictionary_attached`, `mapped_rows`, and `store_totals` appear in `available_outputs` before publication.  

**Constraints / Guardrails**  
- `aggregate` and `publish` are single-use: Reapplying voids the candidate.  
- Requires `store_expanded` to be preloaded (via `expand-store` or starting_stock).  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required.  

**Output**  
The `store_totals` output, ready for publication if it matches the deliverable requirement.
