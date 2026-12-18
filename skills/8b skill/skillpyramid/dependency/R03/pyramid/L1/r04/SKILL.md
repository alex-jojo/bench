---
name: dependency-r03-r04
description: |
  Skill: Account Index Delivery via Direct Mapping with Group Expansion
---

### Skill: Account Index Delivery via Direct Mapping with Group Expansion  
**Purpose**  
Deliver an account index by directly mapping accounts to supplier keys, optionally expanding groups when required.  

**When to Use**  
Use this skill when the target output is `account_index`, and either:  
1. Group expansion (e.g., `expand_account`) is explicitly required, or  
2. Direct indexing via `index_accounts` is sufficient without expansions.  

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and `dictionary_attached`.  
- If group expansion is needed, the group type (e.g., `account`) must be specified.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion required | provides: account_expanded]  
   - Expand the specified group (e.g., `account`) using `expand_account` if needed.  
2. Inspect the worksheet to confirm preconditions and available outputs.  
3. Perform `index_accounts` to generate `account_index` directly, bypassing intermediate expansions.  
4. Verify the output is available in `available_outputs` via inspection.  
5. Publish the result once validated.  

**Verification**  
- Confirm `account_index` is present in `available_outputs` after `index_accounts`.  
- Ensure group expansion (if used) produces the expected output (e.g., `account_expanded`).  

**Constraints / Guardrails**  
- Avoid unnecessary expansions unless explicitly required by the deliverable.  
- This skill cannot handle workflows requiring multiple group expansions or post-indexing processing.  

**Output**  
The `account_index` output is available for subsequent steps, with optional group expansion support.
