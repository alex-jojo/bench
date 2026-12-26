---
name: dependency-r04-r18
description: |
  Period Expansion as a Mandatory Precondition for Publication with Reused Store Expansion
---

### Period Expansion as a Mandatory Precondition for Publication

**Purpose**  
Ensure `period_expanded` is generated before `publish` to satisfy deliverable requirements, while reusing the `expand-store` skill for store group expansion.

**When to Use**  
Use this skill when the deliverable requires `period_expanded` and store expansion is needed as part of the workflow. Requires the base worksheet in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required beyond what is explicitly needed.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Execute `expand_period` to open the exposed period group.  
3. Verify `period_expanded` appears in `available_outputs`.  
4. Publish the worksheet only if `period_expanded` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `period_expanded` are in `available_outputs` after their respective operations. Use `inspect` to validate both outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_period` or `expand-store` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`) are required alongside `period_expanded`.  

**Output**  
The `period_expanded` output, ready for publication if it matches the deliverable requirement. Store expansion is delegated to the `expand-store` skill.
