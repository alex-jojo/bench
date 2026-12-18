---
name: dependency-r08-r14
description: |
  Ensures proper sequencing of operations for account indexing with reusable group expansion
---

### Order of Operations for Indexing Accounts

**Purpose**  
Guarantees `index_accounts` is executed only after required prerequisites, including group expansion and dictionary attachment, to prevent candidate voiding.

**When to Use**  
When processing account-related indexing tasks that require materializing group keys before applying `index_accounts`.

**Inputs / Expected Context**  
- Supplier's batch data with `dictionary_attached`  
- No prior expansion of the `account` group by the supplier or during this order  
- Available outputs: `dictionary_attached`  

**Workflow**  
1. **Materialize account group key**  
   [reuse skill: expand-group-to-materialize-key | when: account expansion required | provides: account_expanded]  
   - Applies `expand_account` via the shared group expansion skill  
   - Verifies `account_expanded` appears in `available_outputs`  

2. **Attach account dictionary**  
   - Ensures `load_dictionary` is executed before `index_accounts`  
   - Confirms `dictionary_attached` is available in `available_outputs`  

3. **Index accounts**  
   - Executes `index_accounts` only after prerequisites are met  
   - If failed, voids candidate as observed in trajectory R14  

**Verification**  
Confirm `account_expanded` and `dictionary_attached` are present in `available_outputs` before attempting `index_accounts`. Failure to meet prerequisites will void the candidate.

**Constraints / Guardrails**  
- **Single-use**: Reusing `expand-group-to-materialize-key` for the same group voids the candidate  
- **Prerequisites**: Requires `dictionary_attached` for successful `index_accounts` execution  
- **Irreversibility**: Failed expansion or indexing permanently voids the candidate  

**Output**  
The `account_index` output, produced only after successful group expansion and dictionary attachment, enabling downstream processing.
