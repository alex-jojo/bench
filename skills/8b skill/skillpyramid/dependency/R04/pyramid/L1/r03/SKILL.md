---
name: dependency-r04-r03
description: |
  Provisional Skill: Period Expansion with Store Expansion Reuse
---

### Provisional Skill: Period Expansion with Store Expansion Reuse  
**Purpose**  
Expand the store group using the shared `expand-store` operation, then expand the period group to generate `period_expanded`, enabling publication when the deliverable requires this specific grouping.  

**When to Use**  
Use this skill when the target output is explicitly `period_expanded` and the workflow requires leveraging the shared `expand-store` operation as a prerequisite. Ensure the base worksheet is available in `starting_stock`.  

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Execute `expand_period` to open the exposed period group.  
3. Verify `period_expanded` is available in `available_outputs`.  
4. Publish the worksheet if `period_expanded` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `period_expanded` appear in `available_outputs` after their respective operations are applied. Use `inspect` to validate outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand-store` or `expand_period` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`) are required alongside `period_expanded`.  

**Output**  
The `period_expanded` output, ready for publication if it matches the deliverable requirement, with `store_expanded` as a prerequisite.
