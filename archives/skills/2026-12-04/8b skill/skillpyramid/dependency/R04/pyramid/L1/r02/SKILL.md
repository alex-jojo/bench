---
name: dependency-r04-r02
description: |
  Provisional Skill: Account Expansion with Shared Store Expansion
---

### Provisional Skill: Account Expansion with Shared Store Expansion

**Purpose**  
Produce `account_expanded` by reusing the shared `expand-store` operation and executing `expand_account`, ensuring compatibility with workflows requiring store expansion prerequisites.

**When to Use**  
Use this skill when the target output is `account_expanded` and store expansion (`store_expanded`) is a prerequisite. Requires the base worksheet in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No additional prerequisites beyond the base worksheet.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Execute `expand_account` to open the exposed account group.  
3. Verify `account_expanded` is available in `available_outputs`.  
4. Publish the worksheet if `account_expanded` meets the deliverable criteria.  

**Verification**  
Confirm `account_expanded` appears in `available_outputs` after `expand_account` is applied. Use `inspect` to validate the output before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand_account` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `period_expanded`) are required alongside `account_expanded`.  

**Output**  
The `account_expanded` output, ready for publication if it matches the deliverable requirement.
