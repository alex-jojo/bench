---
name: dependency-r07-r08
description: |
  Provisional Skill: Reuses group expansion prerequisites to enable publication
---

### Provisional Skill:  
**Rule:** Leverage foundational group expansion operations to enable publication.  
**Applicability:** Applies when the deliverable requires "Deliver one original posting per row with its period, store, source account and signed amount," and the starting_stock includes `account_index` and `dictionary_attached`.  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: group expansion prerequisites | provides: period_expanded, account_expanded, store_expanded]  
2. Publish  

**Verification**  
Confirm `period_expanded`, `account_expanded`, and `store_expanded` are available in `available_outputs` before proceeding.  

**Constraints / Guardrails**  
- Requires `group-expansion-indexing-prerequisites` to be completed first  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 2 calls)  
- Failure to complete prerequisite steps voids the candidate
