---
name: dependency-r02-r18
description: |
  Ensure account expansion prerequisites are met before publication
---

### Provisional Skill: **Account Expansion Requirement**

**Purpose**  
Guarantee foundational data preparation steps are completed before applying account expansion, ensuring required outputs are available for deliverables.

**When to Use**  
When the deliverable requires `account_expanded` and the starting_stock lacks this output. This skill ensures prerequisite operations like dictionary loading and account indexing are completed first.

**Inputs / Expected Context**  
- `starting_stock` must contain the supplier's batch but not `account_expanded`.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: dictionary loading required | provides: dictionary and account index]  
2. Apply `expand_account` to materialize account groups on the worksheet.  
3. Verify `account_expanded` is present in `available_outputs` before publication.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, and `account_expanded` exist in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- `expand_account` must be applied **after** dictionary loading and indexing.  

**Output**  
Provides `account_expanded` as required for deliverables, with foundational data preparation steps completed through reuse.
