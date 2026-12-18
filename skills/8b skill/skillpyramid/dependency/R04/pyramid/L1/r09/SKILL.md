---
name: dependency-r04-r09
description: |
  Provisional Skill: Account Index Creation via Period Expansion
---

### Provisional Skill: Account Index Creation via Period Expansion

**Purpose**  
Create an account index by first expanding the period group to unlock source rows, then applying account indexing logic.

**When to Use**  
- When the target deliverable is `account_index` and `source_rows` are locked behind period expansion.  
- When `account_expanded` and `store_expanded` are available in `starting_stock`.  

**Inputs / Expected Context**  
- `account_expanded` and `store_expanded` from `starting_stock`.  
- A worksheet with `base_worksheet` and optional `dictionary_attached`.  

**Workflow**  
1. [reuse skill: expand-group | when: period | provides: period_expanded]  
2. Use `index_accounts` on the unlocked `source_rows` to generate `account_index`.  
3. Publish the worksheet once `account_index` is produced.  

**Verification**  
- Confirm `period_expanded` is available from the reused skill.  
- Validate `account_index` appears in `available_outputs` after `index_accounts` is applied.  

**Constraints / Guardrails**  
- **Group specificity**: Only valid for period expansion; other groups require separate reuse references.  
- **Prerequisite dependency**: Requires `account_expanded` and `store_expanded` to be preloaded in `starting_stock`.  
- **Irreversible failure**: Applying this skill without required inputs voids the candidate.  

**Output**  
- `account_index` directly satisfies the deliverable by leveraging period expansion as a shared operation.
