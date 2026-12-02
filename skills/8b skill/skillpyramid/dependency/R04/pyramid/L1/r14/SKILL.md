---
name: dependency-r04-r14
description: |
  Index accounts using dictionary and ensure store expansion is completed before proceeding
---

### Index Accounts with Dictionary and Store Expansion

**Purpose**  
Index accounts by leveraging the attached dictionary and ensuring store expansion is completed before proceeding.

**When to Use**  
Use this skill when indexing accounts requires an attached dictionary and an expanded store group. Ensure the base worksheet is available in `starting_stock` and that no redundant indexing operations are present.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `dictionary_attached` output must be available.  
- `store_expanded` output must be available (via `expand-store`).  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion required | provides: store_expanded]  
2. Verify `store_expanded` is available in `available_outputs`.  
3. Confirm `dictionary_attached` exists in `available_outputs`.  
4. Apply `index_accounts` to generate `account_index` if not already present.  
5. Validate `account_index` is available before proceeding to publication.  

**Verification**  
Check that `store_expanded` and `dictionary_attached` are in `available_outputs` before applying `index_accounts`. Use `inspect` to confirm `account_index` is generated without redundancy.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `index_accounts` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if `account_index` is already present in `starting_stock`.  

**Output**  
The `account_index` output, ready for publication if it matches the deliverable requirement.
