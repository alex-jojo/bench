---
name: dependency-r03-r04
description: |
  Generate account_expanded by reusing expand-account tool
---

### Provisional Skill: Account Expansion via Expand Account Reuse

**Supported Rules:**  
1. [reuse skill: expand-account | when: account expansion needed | provides: account_expanded] to expose the account group before applying `index_accounts`. 

**Applicability:**  
- Valid when the target is to deliver `account_expanded` and the starting stock includes `dictionary_attached`.  
- Requires `expand_account` if intermediate expansions (e.g., `account_expanded`) are needed for downstream processing.  

**Citations:**  
- Trajectory **R04** demonstrates that `expand_account` directly produces `account_expanded` when `dictionary_attached` is present.  
- The inclusion of `expand_account` aligns with shared reusable components identified in the analysis.  

**Note:** This skill assumes the starting stock includes `dictionary_attached`. If absent, the workflow would diverge, but this case does not address that scenario.
