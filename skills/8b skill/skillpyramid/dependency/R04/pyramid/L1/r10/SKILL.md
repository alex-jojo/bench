---
name: dependency-r04-r10
description: |
  Mapping Line Assignment Requires Account, Period Expansion, Dictionary Attachment, and Optional Store Expansion
---

### Provisional Skill: **Mapping Line Assignment Requires Account, Period Expansion, Dictionary Attachment, and Optional Store Expansion**

**Purpose**  
Assign reporting lines to original postings using account and period expansions, dictionary attachment, and optionally store expansion, depending on deliverable requirements.

**When to Use**  
Use this skill when the target output is `mapped_rows`, and store expansion (`store_expanded`) is optional but may be required for downstream aggregation (e.g., `store_totals`). Ensure the base worksheet is available in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `account_expanded` and `period_expanded` must be available for mapping.  
- `load_dictionary` must precede `map_lines` to enable mapping.  
- [reuse skill: expand-store | when: store_expanded needed | provides: store_expanded]  

**Workflow**  
1. [reuse skill: expand-store | when: store_expanded needed | provides: store_expanded] (optional, if store-level grouping is required).  
2. Execute `expand_account` and `expand_period` to produce `account_expanded` and `period_expanded`.  
3. Run `load_dictionary` to attach the account dictionary.  
4. Apply `map_lines` to assign reporting lines to postings, using the expanded accounts, periods, and dictionary.  
5. Verify `mapped_rows` is available in `available_outputs`.  
6. Publish the worksheet if `mapped_rows` meets the deliverable criteria.  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` is applied. Use `inspect` to validate the output before publication. Check for `store_expanded` if store-level grouping is required.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying any operation voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `store_expanded`) are required alongside `account_expanded` and `period_expanded`.  
- Store expansion (`expand-store`) is optional and must be explicitly triggered if needed.  

**Output**  
The `mapped_rows` output, ready for publication if it matches the deliverable requirement. `store_expanded` is available if store-level grouping was triggered.
