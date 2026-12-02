---
name: dependency-r04-r12
description: |
  Provisional Skill: Dictionary Attachment Prerequisites with Store Expansion
---

### Provisional Skill: Dictionary Attachment Prerequisites with Store Expansion  
**Purpose**  
Ensure `load_dictionary` is applied only after necessary expansions, including store expansion, to meet prerequisites for dictionary attachment.  

**When to Use**  
Use this skill when the target output is `dictionary_attached`, and the worksheet requires store expansion (`store_expanded`) as a prerequisite for dictionary attachment.  

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `expand_store` must be available to generate `store_expanded`.  
- No conflicting operations (e.g., incomplete expansions or missing indexes).  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Execute `load_dictionary` to attach the dictionary, ensuring `store_expanded` is available.  
3. Verify `dictionary_attached` is produced and meets deliverable criteria.  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` after `expand_store` is applied. Validate `dictionary_attached` is generated without conflicts.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_store` or `load_dictionary` voids the candidate.  
- Requires `starting_stock` and `store_expanded` to be available.  
- Cannot be used if other expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `dictionary_attached` output, contingent on successful store expansion and prerequisite fulfillment.
