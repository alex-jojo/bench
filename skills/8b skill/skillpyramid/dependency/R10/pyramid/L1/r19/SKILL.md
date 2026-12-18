---
name: dependency-r10-r19
description: |
  Provisional Skill: **Account Index Generation Dependency** with expanded group reuse
---

### Provisional Skill: **Account Index Generation Dependency**

**Purpose**  
Generate the `account_index` deliverable by first expanding the account group using a reusable atomic operation, then executing the required indexing step.

**When to Use**  
When the deliverable explicitly requires `account_index`, and the starting_stock includes `store_expanded`/`period_expanded` (required for group expansion). This skill delegates group expansion to a shared atomic operation.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- No prerequisites like `mapped_rows` or `store_totals` required for this atomic step  

**Workflow**  
1. **Expand the account group**:  
   ```text
   [reuse skill: expand-group-and-publish | when: account expansion needed | provides: expanded account group]
   ```  
   This step ensures `account_expanded` is generated and the worksheet is finalized via publication.  
2. **Generate the account index**:  
   Execute `index_accounts` to create the batch index linking source accounts to supplier record keys.  

**Verification**  
Confirm the `account_index` output is present in `available_outputs` before publication. The `inspect` step confirms `account_expanded` is available, and `index_accounts` is executed to fulfill the deliverable.  

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding the account group. Other expansions or additional steps must be handled in separate skills.  
- **Mandatory Indexing**: `index_accounts` is a required step for `account_index`; skipping it will void the candidate.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `account_index` deliverable and a finalized worksheet ready for submission.
