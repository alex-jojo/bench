---
name: dependency-r08-r06
description: |
  Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion
---

### Provisional Skill: Reporting-Line Assignment Workflow with Group Expansion  
**Purpose**  
Assign reporting lines to original postings by first expanding necessary groups (e.g., account, period, store) to unlock required keys, then mapping lines using indexed accounts and attached dictionaries.

**When to Use**  
When the deliverable requires `mapped_rows` and group expansions (e.g., `account_expanded`, `period_expanded`) are prerequisites for mapping. Use this workflow to ensure group keys are materialized before line assignment.

**Inputs / Expected Context**  
- Supplier batch with `source_rows` and starting_stock elements (e.g., `account_index`, `dictionary_attached`).  
- No prior expansions of the same group (e.g., `account_expanded`) applied by the supplier or during this order.  

**Workflow**  
1. **Expand Required Group**:  
   [reuse skill: expand-group-to-materialize-key | when: expanding account group | provides: account_expanded]  
   *Materializes `account_expanded` to unlock account-level keys for indexing.*  

2. **Index Accounts**:  
   `index_accounts` → Produces `account_index` for linking source accounts to supplier keys.  

3. **Load Dictionary**:  
   `load_dictionary` → Attaches the account dictionary to the workbook.  

4. **Map Lines**:  
   `map_lines` → Assigns reporting lines to original postings using `account_index` and `dictionary_attached`.  

5. **Publish**:  
   `publish` → Submits `mapped_rows` as the deliverable when all prerequisites are satisfied.  

**Verification**  
Confirm `account_expanded`, `account_index`, and `dictionary_attached` are present in `available_outputs` before mapping. Validate `mapped_rows` is available and unvoided before publication.  

**Constraints / Guardrails**  
- **Single-use**: Reapplying `expand-group-to-materialize-key` on the same group voids the candidate.  
- **Prerequisites**: Ensure `account_expanded` is generated before `index_accounts`.  
- **Irreversibility**: Failed expansions or missing prerequisites permanently void the candidate.  

**Output**  
The `mapped_rows` deliverable, derived from expanded group keys, indexed accounts, and attached dictionaries.
