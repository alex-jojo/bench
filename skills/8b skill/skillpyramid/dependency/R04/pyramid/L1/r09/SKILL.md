---
name: dependency-r04-r09
description: |
  Provisional Skill: Account Index Production via Period and Store Expansion
---

### Provisional Skill: Account Index Production via Period and Store Expansion

**Purpose**  
Produce the `account_index` by first expanding the store group, then the period group, and finally indexing accounts. This ensures all foundational expansions are in place before generating the index.

**When to Use**  
Use this skill when the target output is `account_index`, and the starting stock includes `account_expanded` and `store_expanded`. The `period_expanded` group must be expanded to unlock `source_rows`, which is a prerequisite for `index_accounts`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `account_expanded` and `store_expanded` must be available from `starting_stock`.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Execute `expand_period` to open the exposed period group.  
3. Execute `index_accounts` to produce `account_index` using `source_rows` from `period_expanded` and `account_expanded`.  
4. Publish the worksheet if `account_index` meets the deliverable criteria.  

**Verification**  
Confirm `store_expanded` and `period_expanded` appear in `available_outputs` after their respective operations. Use `inspect` to validate the outputs before publication.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying any operation voids the candidate.  
- Requires `starting_stock` to contain `account_expanded` and `store_expanded`.  
- Cannot be used if other grouping expansions (e.g., `period_expanded`) are unnecessary.  

**Output**  
The `account_index` output, ready for publication if it matches the deliverable requirement.
