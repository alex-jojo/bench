---
name: dependency-r04-r15
description: |
  Provisional Skill: **Dependency on Source Rows for Mapping with Store Expansion**
---

### Provisional Skill: **Dependency on Source Rows for Mapping with Store Expansion**

**Purpose**  
Address the dependency on `source_rows` for mapping by explicitly expanding the store group to generate required data, ensuring `map_lines` can execute toward producing `store_totals`.

**When to Use**  
Use this skill when the target output is `store_totals` and `source_rows` are missing. It ensures `source_rows` are generated via store expansion before proceeding with mapping.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No direct `source_rows` in available outputs.  
- `expand_store` is available as a prerequisite.  

**Workflow**  
1. [reuse skill: expand-store | when: store group needs expansion | provides: source_rows]  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Confirm `source_rows` are now present (generated via store expansion).  
4. Execute `map_lines` to assign reporting lines to original postings.  
5. Proceed to `aggregate` for `store_totals` if `mapped_rows` are successfully generated.  

**Verification**  
Confirm `store_expanded` and `source_rows` appear in `available_outputs` after `expand_store` is applied. Use `inspect` to validate outputs before mapping.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_store` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `store_expanded` output and `source_rows`, enabling successful execution of `map_lines` toward `store_totals`.
