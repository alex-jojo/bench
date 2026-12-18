---
name: dependency-r03-r12
description: |
  Ensure account expansion and dictionary attachment before indexing
---

### Provisional Skill: **Prerequisite Dependency for Account Indexing**

**Purpose**  
Ensure the account group is expanded and the dictionary is attached before generating the `account_index`.

**When to Use**  
Use this skill when you need to establish prerequisites for account indexing, including group expansion and dictionary attachment.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet.  
- The group to expand must be specified as "account" (via `expand-group`).  
- The `load_dictionary` tool must be executed to attach the dictionary.  

**Workflow**  
1. [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]  
2. Execute `load_dictionary` to attach the account dictionary.  
3. Execute `index_accounts` to generate the `account_index` from `source_rows`.  

**Verification**  
Check that `account_expanded`, `dictionary_attached`, and `account_index` are present in `available_outputs` after completing the steps.  

**Constraints / Guardrails**  
- This skill assumes `expand-group` is correctly configured for account expansion.  
- Fails if `load_dictionary` or `index_accounts` are missing or misapplied.  
- Does not handle multiple group expansions or workflows requiring additional steps.  

**Output**  
The `account_index` is available for subsequent processing.
