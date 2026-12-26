---
name: dependency-r04-r01
description: |
  Expand store group using shared expand-store skill for direct publication
---

### Provisional Skill: Store Expansion for Direct Publication

**Purpose**  
Expand the store group using the shared `expand-store` skill to generate `store_expanded` output, enabling immediate publication when the deliverable requires this specific grouping.

**When to Use**  
Use this skill when the target output is explicitly `store_expanded` and no other grouping expansions (e.g., `account_expanded`, `period_expanded`) are needed. Ensure the base worksheet is available in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion needed | provides: store_expanded]  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Publish the worksheet if `store_expanded` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` after the shared skill is applied. Use `inspect` to validate the output before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying the shared skill voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `store_expanded` output, ready for publication if it matches the deliverable requirement.
