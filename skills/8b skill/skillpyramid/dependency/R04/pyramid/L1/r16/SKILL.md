---
name: dependency-r04-r16
description: |
  Mapping Lines Requires Prerequisites and Correct Order with Store Expansion
---

### Provisional Skill: Mapping Lines Requires Prerequisites and Correct Order with Store Expansion

**Purpose**  
Ensure `map_lines` and `aggregate` succeed by explicitly expanding the store group before mapping, while maintaining dependency integrity.

**When to Use**  
Use this skill when the target deliverable requires `store_totals` and the workflow includes `map_lines`, `aggregate`, and mandatory `store_expanded` expansion. Apply after `load_dictionary` and before `map_lines`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `dictionary_attached` must be available (from `load_dictionary`).  
- `store_expanded` must be generated via `expand_store` before `map_lines`.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion needed | provides: store_expanded]  
2. Verify `store_expanded` appears in `available_outputs` via `inspect`.  
3. Apply `map_lines` only if `source_rows` and `account_index` are available.  
4. Execute `aggregate` to produce `store_totals` after successful `map_lines`.  
5. Publish the worksheet if `store_totals` matches the deliverable criteria.  

**Verification**  
Confirm `store_expanded` is present post-`expand_store`, and `map_lines` succeeds without voiding the candidate. Use `inspect` to validate outputs at each step.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying any step voids the candidate.  
- `expand_store` is mandatory for `map_lines` success; omitting it risks workflow failure.  
- Requires `starting_stock` to contain the base worksheet and `dictionary_attached`.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `store_totals` deliverable, produced via `map_lines` and `aggregate` after ensuring `store_expanded` is available.
