---
name: dependency-r08-r07
description: |
  Aggregate store totals after mapping and dictionary loading with group expansion
---

### Aggregate Store Totals After Mapping and Dictionary Loading

**Purpose**  
Produce `store_totals` by first expanding the store group, loading the dictionary, mapping lines, and aggregating results. This skill ensures proper prerequisite ordering and handles publication conditions.

**When to Use**  
When the deliverable requires `store_totals` and the starting stock includes `source_rows`, `account_expanded`, `period_expanded`, and `store_expanded`. Use this skill to ensure correct prerequisite sequencing and publication readiness.

**Inputs / Expected Context**  
- `source_rows` (supplier batch)  
- `account_expanded`, `period_expanded`, `store_expanded` (from group expansion)  
- No prior expansion of the same group applied by the supplier or during this order  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: store group needed | provides: store_expanded]  
2. Ensure `dictionary_attached` is available via `load_dictionary`  
3. Apply `map_lines` to generate `mapped_rows`  
4. Use `aggregate` to produce `store_totals`  
5. Verify `store_totals` is available before `publish`  

**Verification**  
Confirm `store_totals` appears in `available_outputs` and matches expected schema. Ensure no prerequisites are missing (e.g., `dictionary_attached`, `mapped_rows`).  

**Constraints / Guardrails**  
- Single-use: Reapplying expansion voids the candidate  
- Prerequisites: `load_dictionary` must precede `map_lines`  
- Publication: `publish` only valid after `store_totals` is generated  

**Output**  
`store_totals` containing aggregated store-level data, ready for submission as the deliverable
