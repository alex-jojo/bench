---
name: dependency-r10-r04
description: |
  Provisional Skill: Index Accounts for Batch Index Delivery
---

### Provisional Skill: Index Accounts for Batch Index Delivery

**Supported Rule**:  
When the required deliverable is the `account_index` (linking source accounts to supplier record keys), delegate to the shared atomic operation [reuse skill: index-accounts-for-account-index | when: account-index-delivery | provides: account-index-generation]. This bypasses expansion steps (e.g., `expand_account`, `expand_store`) and mapping steps (`map_lines`), as observed in trajectory **R04**. The shared operation ensures `account_index` is generated and enables publication.

**Applicability**:  
This rule applies when:  
- The target is to deliver `account_index`.  
- The `dictionary_attached` and `base_worksheet` are already present in `starting_stock` (as in R04).  
- No intermediate expansion or mapping is explicitly required by the work order.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `index-accounts-for-account-index` fail if prerequisites (e.g., `dictionary_attached`) are missing? Not ruled out here.  
- **Evidence-Ruled-Out Possibility**: Expansion steps (`expand_account`, etc.) or mapping (`map_lines`) are unnecessary for this specific deliverable, as their omission did not prevent success in R04.  

**Trajectory Evidence**:  
- In R04, `index_accounts` was called once (Step 2), producing `account_index` (available in Step 3).  
- Publication succeeded immediately after (Step 4), confirming the deliverable was met.  

**Note**: A single example cannot establish universal rules. Alternative paths (e.g., involving expansions) may exist but were not tested here.
