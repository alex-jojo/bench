---
name: dependency-r12-r02
description: |
  Provisional Skill for Store Handoff Tasks
---

### Provisional Skill for Store Handoff Tasks

**Supported Rule:**  
If the required output is `store_expanded`, apply `expand_store` to materialize the store key on records. This action directly produces the needed output and enables publication.

**Applicability:**  
This rule applies when the target is to hand off a worksheet with `store_expanded` and the initial worksheet lacks this output. The trajectory confirms that `expand_store` alone suffices to meet the deliverable, as observed in step 3 where `store_expanded` appeared in `available_outputs` after the expansion.

**Unresolved Cases:**  
- The trajectory included an unnecessary `expand_account` step, which produced `account_expanded` but was not required for the deliverable. This suggests an alternative explanation (e.g., overcautious processing) but is not ruled out by evidence.  
- Whether `expand_account` could ever be necessary for `store_expanded` remains untested in this instance.  

**Evidence:**  
- Trajectory R02: After `expand_store` (step 3), `store_expanded` was available, allowing successful publication (step 4).  
- The `inspect` step (step 1) provided no new information, as the required output was already in the starting stock (`base_worksheet`, `account_index`).  

**Note:** A single example cannot establish that `expand_store` is *always* sufficient or that `expand_account` is *never* needed. Alternative dependencies (e.g., account indexing) may exist in other configurations.
