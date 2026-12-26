---
name: dependency-r04-r04
description: |
  Dictionary Attachment and Publication Workflow with Store Expansion
---

### Dictionary Attachment and Publication Workflow with Store Expansion  
**Purpose**  
Attach the dictionary to the worksheet and publish when the deliverable requires `dictionary_attached`, with an initial store group expansion to prepare the base worksheet.

**When to Use**  
Use this skill when the target output is `dictionary_attached` and the starting_stock includes `base_worksheet` and `account_index`. Ensure no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed alongside `store_expanded`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: base_worksheet available | provides: store_expanded]  
   Execute `expand_store` to open the exposed store group.  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Execute `load_dictionary` to attach the dictionary.  
4. Verify `dictionary_attached` is available in `available_outputs`.  
5. Publish the worksheet if `dictionary_attached` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `dictionary_attached` appear in `available_outputs` after their respective operations. Use `inspect` to validate outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_store` or `load_dictionary` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `dictionary_attached` output, ready for publication if it matches the deliverable requirement.
