---
name: dependency-r10-r08
description: |
  Sequentially expand store, period, and account groups using the reusable `expand-group` operation to generate `source_rows` for the target deliverable.
---

### Provisional Skill: Sequential Expansion for Source Rows using Reusable Group Expansion

**Purpose**  
Expand groups in sequence (store → period → account) using the reusable `expand-group` operation to generate `source_rows` for the target deliverable.

**When to Use**  
- When the deliverable requires `source_rows` with period, store, source account, and signed amount details.  
- When `account_index` and `dictionary_attached` are present in starting stock.  

**Inputs / Expected Context**  
- `account_index` and `dictionary_attached` must be available from starting stock.  
- No pre-existing `store_expanded`, `period_expanded`, or `account_expanded` outputs.  

**Workflow**  
1. [reuse skill: expand-group | when: expand store | provides: store_expanded]  
2. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
3. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
4. Publish the worksheet once all three expanded groups are available.  

**Verification**  
- Confirm `store_expanded`, `period_expanded`, and `account_expanded` appear in `available_outputs`.  
- Validate publication succeeds after all required expansions.  

**Constraints / Guardrails**  
- Each `expand-group` operation must target the outermost remaining group.  
- Cannot reuse `expand-group` for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  
- The sequence is fixed for this deliverable; alternative orders may require different workflows.  

**Output**  
- `source_rows` generated through sequential group expansion, satisfying the deliverable requirements.
