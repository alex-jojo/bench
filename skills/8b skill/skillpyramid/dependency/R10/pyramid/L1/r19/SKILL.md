---
name: dependency-r10-r19
description: |
  Provisional Skill: Account Index Delivery Workflow with Group Expansion
---

### Provisional Skill: Account Index Delivery Workflow with Group Expansion

**Purpose**  
Provision an account index delivery workflow that expands the account group using a shared reusable operation before generating the `account_index` output.

**When to Use**  
- When the deliverable requires `account_index` and the account group needs direct expansion.  
- When no additional grouping or mapping operations are needed beyond the account expansion.  

**Inputs / Expected Context**  
- The worksheet must contain the necessary preconditions (e.g., `dictionary_attached` for account expansion).  
- The target output must be `account_index`.  

**Workflow**  
1. [reuse skill: expand-group | when: account expansion needed | provides: account_expanded]  
2. Apply the `index_accounts` tool to generate the `account_index` output.  
3. Verify the `account_index` is available in `available_outputs`.  
4. Publish the worksheet once the `account_index` meets the deliverable criteria.  

**Verification**  
- Confirm the `account_expanded` output is present in `available_outputs` before `index_accounts`.  
- Ensure `account_index` is generated and publication succeeds after all required outputs are available.  

**Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires the account group to be the outermost remaining group in the worksheet.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  
- Must ensure `dictionary_attached` is present before `index_accounts` is applied.  

**Output**  
- The `account_index` output directly satisfies the deliverable, with group expansion handled via the shared `expand-group` skill.
