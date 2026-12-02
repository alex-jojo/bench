---
name: dependency-r10-r13
description: |
  Validate group expansion preconditions before applying expand-group
---

### Provisional Skill: **Account Expansion Precondition Validator**

**Purpose**  
Ensure the target group is the outermost remaining group before applying expand-group, preventing irreversible candidate voids.

**When to Use**  
- When expanding an account group requires verifying group nesting constraints.  
- When the deliverable requires `account_expanded` but risks invalid expansion sequences.  

**Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` for account expansion.  
- The target group must be the outermost remaining group in the worksheet.  

**Workflow**  
1. [reuse skill: expand-group | when: group is outermost | provides: direct expansion]  
   - Apply `expand_account` only if the account group is the outermost remaining group.  
2. Verify the expanded group output (`account_expanded`) is available in `available_outputs`.  
3. If the group is not outermost, reject expansion to avoid candidate voids (as seen in trajectory R13).  

**Verification**  
- Confirm the group is the outermost remaining group before expansion.  
- Ensure `account_expanded` is available only when the group is valid for expansion.  

**Constraints / Guardrails**  
- Expansion is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the group to be the outermost remaining group; otherwise, expansion is invalid.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- Prevents invalid `expand_account` applications that lead to candidate voids.  
- Delegates to `expand-group` when preconditions are satisfied.
