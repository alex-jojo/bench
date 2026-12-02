---
name: dependency-r01-r13
description: |
  Provisional Skill: **Account Expansion Requires Dictionary Attachment with Group Publish**
---

### Provisional Skill: **Account Expansion Requires Dictionary Attachment with Group Publish**

**Purpose**  
Expand account groups using the `expand-group-publish` skill, which handles group expansion and publication, while ensuring prerequisite dictionary attachment and account indexing.

**When to Use**  
Use this skill when the deliverable requires `account_expanded` as a deliverable, with the guarantee that the account dictionary is attached and accounts are indexed before expansion.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The account dictionary must be attached (`dictionary_attached`).  
- The account index must be built (`account_index`).  

**Workflow**  
1. **Load Dictionary**: Attach the account dictionary using `load_dictionary` to establish supplier record linkage.  
2. **Index Accounts**: Build the account index with `index_accounts` to map source accounts to supplier keys.  
3. **Expand and Publish**: Reuse `[reuse skill: expand-group-publish | when: account expansion | provides: account_expanded]` to expand the account group and publish the worksheet.  

**Verification**  
- Confirm `account_expanded` is available in `available_outputs`.  
- Validate `task_success`: `true` and `publication_accepted`: `true` after publication.  

**Constraints / Guardrails**  
- **Prerequisite Enforcement**: This skill assumes `dictionary_attached` and `account_index` are already available. Missing prerequisites will cause irreversible failure.  
- **Single Use**: `expand-group-publish` must be used only for account expansion; other group types are invalid.  
- **No Redundancy**: This skill must be used only when `account_expanded` is the sole required output.  

**Output**  
- The `account_expanded` group key is available in `available_outputs`.  
- The worksheet is published, fulfilling the deliverable.
