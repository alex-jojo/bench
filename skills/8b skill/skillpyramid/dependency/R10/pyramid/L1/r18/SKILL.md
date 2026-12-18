---
name: dependency-r10-r18
description: |
  Enforce account expansion precedence using shared atomic operation
---

### Account Expansion Precedence
**Purpose**  
Ensure account expansion is completed before other group expansions by reusing the shared atomic operation.

**When to Use**  
When deliverables require `account_expanded` as prerequisite for downstream operations involving store or period expansions.

**Inputs / Expected Context**  
- Preloaded `base_worksheet` from `starting_stock`  
- No intermediate outputs like `mapped_rows` or `account_index` required  

**Workflow**  
1. **Invoke Reusable Operation**:  
   - [reuse skill: expand-group-and-publish | when: account expansion required | provides: account_expanded]  
2. **Proceed with Other Expansions**:  
   - Only attempt `expand_store`/`expand_period` after confirming `account_expanded` is in `available_outputs`  

**Verification**  
- Confirm `account_expanded` appears in `available_outputs` before attempting subsequent expansions  
- Validate publication succeeds through the reusable skill's finalization  

**Constraints / Guardrails**  
- **Single Expansion**: Only allows account expansion via the reusable skill  
- **Order Dependency**: Cannot expand other groups until account expansion is complete  
- **Irreversible**: Publication through reusable skill ends the order  

**Output**  
- `account_expanded` from reusable operation  
- Finalized worksheet ready for submission after completing required expansion sequence
