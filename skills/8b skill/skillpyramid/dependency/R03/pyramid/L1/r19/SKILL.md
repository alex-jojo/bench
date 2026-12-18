---
name: dependency-r03-r19
description: |
  Create the account_index deliverable by reusing the expand-group skill for group expansion before indexing.
---

### Account Index Creation with Group Expansion Reuse

**Purpose**  
Generate the `account_index` deliverable by reusing the `expand-group` skill to expand required groups before applying the `index_accounts` tool.

**When to Use**  
Use this skill when the `account_index` deliverable is required and the base worksheet, along with expanded group outputs (`account_expanded`, `store_expanded`), are either pre-supplied or can be generated via the `expand-group` skill.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet.  
- The `dictionary_attached` output must be available for account expansion (if not pre-supplied).  
- The group to expand (store or account) must be specified if expansion is required.  

**Workflow**  
1. [reuse skill: expand-group | when: need account expansion | provides: account_expanded]  
   - Expand the account group using `expand_account` to produce `account_expanded` if not already available.  
2. [reuse skill: expand-group | when: need store expansion | provides: store_expanded]  
   - Expand the store group using `expand_store` to produce `store_expanded` if not already available.  
3. Apply the `index_accounts` tool to generate the `account_index` from the base worksheet and expanded groups.  
4. Publish the `account_index` deliverable once it is confirmed in `available_outputs`.  

**Verification**  
- Confirm `account_expanded` and `store_expanded` are available before applying `index_accounts`.  
- Validate that `account_index` is present in `available_outputs` before publishing.  

**Constraints / Guardrails**  
- This skill assumes `expand-group` handles group expansion; it does not perform multi-group expansions or workflows requiring additional steps (e.g., period expansion).  
- If `dictionary_attached` is missing, the workflow fails unless explicitly handled in prior steps.  
- Premature publication without `account_index` results in a rejected submission.  

**Output**  
The `account_index` deliverable is available for submission after successful expansion and indexing.
