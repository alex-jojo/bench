---
name: dependency-r04-r19
description: |
  Attach dictionary and expand store group as prerequisites for publication
---

### Dictionary Attachment with Store Expansion

**Purpose**  
Ensure `dictionary_attached` and `store_expanded` are available before publication, leveraging shared operations for consistency.

**When to Use**  
Use this skill when the deliverable requires both `dictionary_attached` and `store_expanded`, ensuring foundational expansions are completed before publication.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion needed | provides: store_expanded]  
2. Execute `load_dictionary` to attach the account dictionary.  
3. Verify `dictionary_attached` and `store_expanded` are in `available_outputs`.  
4. Publish the worksheet if both outputs meet the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `dictionary_attached` appear in `available_outputs` after their respective operations. Use `inspect` to validate outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying any operation voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
Both `dictionary_attached` and `store_expanded` outputs, ready for publication if they match the deliverable requirement.
