---
name: dependency-r11-r05
description: |
  Mapping Line Assignment Requires Indexing and Period Expansion via Shared Expand Operation
---

### Mapping Line Assignment Requires Indexing and Period Expansion via Shared Expand Operation

**Purpose**  
Produce `mapped_rows` by first indexing accounts, expanding period groups via the shared `expand-group-output` skill, and then mapping lines, followed by publication.

**When to Use**  
Use this skill when the deliverable requires `mapped_rows` and period expansion is needed, leveraging the shared `expand-group-output` skill for group expansion.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch and `dictionary_attached` (if required by the expand operation).  
- `account_expanded` and `store_expanded` must be present from starting_stock.  
- No intermediate steps (e.g., aggregation or multiple expansions) are required for the deliverable.  

**Workflow**  
1. **Index Accounts**: Use `index_accounts` to create `account_index` (step 1), ensuring the prerequisite for `map_lines` is met.  
2. **Expand Period Group**:  
   [reuse skill: expand-group-output | when: expand period group | provides: period_expanded]  
   (step 2)  
3. **Map Lines**: Once `account_index` and `period_expanded` are available, execute `map_lines` to produce `mapped_rows` (step 3).  
4. **Publish Final Output**: Submit the worksheet with `mapped_rows` as the deliverable (step 4).  

**Verification**  
- Confirm `period_expanded` is generated via the shared `expand-group-output` skill.  
- Validate `mapped_rows` appears in `available_outputs` and publication succeeds.  

**Constraints / Guardrails**  
- Only supports single-group expansion via the shared `expand-group-output` skill.  
- Requires `account_expanded` and `store_expanded` from starting_stock.  
- No additional expansions or intermediate steps (e.g., aggregation) are allowed.  

**Output**  
- The `mapped_rows` deliverable produced through indexed accounts, expanded period groups, and line mapping.  
- The worksheet published with the deliverable fulfilled.
