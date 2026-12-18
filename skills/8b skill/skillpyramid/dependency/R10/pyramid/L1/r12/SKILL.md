---
name: dependency-r10-r12
description: |
  Provisional Skill: Prerequisite Dependency for Account Indexing with Group Expansion
---

### Provisional Skill: Prerequisite Dependency for Account Indexing with Group Expansion

**Purpose**  
Ensure the `load_dictionary` tool is executed before `index_accounts` to generate the `account_index`, while reusing the shared group expansion and publication capability.

**When to Use**  
When the deliverable requires the `account_index` and the `dictionary_attached` output is needed for the indexing process. This skill ensures prerequisite tool ordering and leverages reusable group expansion.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- No prerequisites like `mapped_rows` or `store_totals` required for this atomic step  

**Workflow**  
1. **Reuse Group Expansion**:  
   [reuse skill: expand-group-and-publish | when: account expansion required | provides: account_expanded]  
   - The shared skill handles expansion and publication, ensuring `account_expanded` is available  

2. **Load Dictionary**:  
   - Execute `load_dictionary` to attach the account dictionary, ensuring it is available for subsequent operations  

3. **Index Accounts**:  
   - Execute `index_accounts` to generate the `account_index` using the attached dictionary  

**Verification**  
Confirm the `account_expanded` output is in `available_outputs` before publishing. Validate that `dictionary_attached` is present before calling `index_accounts`. Publication succeeds only if all prerequisites are met and the expanded output is valid.

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding one group (`account_expanded`). Multiple expansions or additional steps (e.g., `map_lines`, `aggregate`) must be handled in separate skills.  
- **Prerequisite Order**: `load_dictionary` must precede `index_accounts` to avoid candidate voids.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `account_index` and a finalized worksheet ready for submission, with `account_expanded` and `dictionary_attached` as prerequisites.
