---
name: dependency-r04-r05
description: |
  Mapping with Dictionary and Period Expansion using Expand Store
---

### Provisional Skill: Mapping with Dictionary and Period Expansion

**Purpose**  
Map source rows to reporting lines using a dictionary and period expansion, leveraging shared operations like `expand_store` for consistency.

**When to Use**  
Use this skill when the target deliverable is `mapped_rows` and `store_expanded` requires explicit expansion via `expand_store`. Ensure `account_expanded` and `source_rows` are available in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `account_expanded` and `store_expanded` must be available, or `expand_store` must be called if missing.  
- `source_rows` must be accessible via the base worksheet or derived outputs.  

**Workflow**  
1. [reuse skill: expand-store | when: store_expanded is missing | provides: store_expanded]  
2. Execute `load_dictionary` to attach the account dictionary.  
3. Execute `expand_period` to open the period group.  
4. Execute `map_lines` to assign reporting lines.  
5. Publish the worksheet if `mapped_rows` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `period_expanded` appear in `available_outputs` after their respective operations. Use `inspect` to validate outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_store` or other steps voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `mapped_rows` output, ready for publication if it matches the deliverable requirement.
