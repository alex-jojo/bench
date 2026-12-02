---
name: dependency-r04-r17
description: |
  Provisional Skill: Ordered Processing for Reporting-Line Mapping with Store Expansion
---

### Provisional Skill: Ordered Processing for Reporting-Line Mapping with Store Expansion

**Purpose**  
Ensure proper sequencing of dictionary attachment, store expansion, mapping, and aggregation to produce `mapped_rows` and `store_totals` for reporting deliverables.

**When to Use**  
Use this skill when the target deliverable requires `mapped_rows` and `store_totals`, necessitating the sequence: store expansion, dictionary attachment, mapping, and aggregation. Ensure the base worksheet is available in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: store_expansion_required | provides: store_expanded]  
   - Reuse the `expand-store` skill to open the store group and generate `store_expanded`.  
2. Execute `load_dictionary` to attach the account dictionary, ensuring it is available for mapping.  
3. Execute `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
4. Execute `aggregate` to generate `store_totals` from `mapped_rows`.  
5. Verify `store_totals` is available in `available_outputs` using `inspect`.  
6. Publish the worksheet if `store_totals` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded`, `dictionary_attached`, `mapped_rows`, and `store_totals` appear in `available_outputs` after respective steps. Use `inspect` to validate outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying any tool voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  
- `map_lines` and `aggregate` depend on prior steps; skipping them invalidates subsequent operations.  

**Output**  
The `store_totals` output, ready for publication if it matches the deliverable requirement.
