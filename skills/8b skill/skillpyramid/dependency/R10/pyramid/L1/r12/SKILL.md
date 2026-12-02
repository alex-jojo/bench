---
name: dependency-r10-r12
description: |
  Provisional Skill: **Account Expansion as a Prerequisite for Indexing**
---

### Provisional Skill: **Account Expansion as a Prerequisite for Indexing**

**Purpose**  
Expand the account group before indexing, ensuring prerequisite operations are completed to avoid failures.

**When to Use**  
- When account expansion (`account_expanded`) is required as a prerequisite for `index_accounts`.  
- When the workflow must explicitly validate group expansion before proceeding to indexing.  

**Inputs / Expected Context**  
- The worksheet must contain the `expand-group` skill for account expansion.  
- The target output must be `account_expanded` for indexing to proceed.  

**Workflow**  
1. [reuse skill: expand-group | when: expand account group | provides: expand account]  
2. Verify `account_expanded` is available in `available_outputs`.  
3. Proceed to `index_accounts` only if `account_expanded` is confirmed.  
4. Publish the worksheet once the expanded group meets the deliverable criteria.  

**Verification**  
- Confirm `account_expanded` is present in `available_outputs` after expansion.  
- Ensure publication succeeds after validation.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after `account_expanded` is already present.  
- Requires the account group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  
- Depends on `expand-group` constraints for group expansion validity.  

**Output**  
- The `account_expanded` output directly satisfies the prerequisite for `index_accounts`.
