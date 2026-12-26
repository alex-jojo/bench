---
name: dependency-r01-r09
description: |
  Provisional Skill: Account Expansion Precedent for Indexing
---

### Provisional Skill: Account Expansion Precedent for Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_account` operation must first be executed to produce `account_expanded`. This is evidenced by the trajectory **R09**, where `expand_account` (Step 2) was required before `index_accounts` (Step 3) could successfully produce `account_index`. The observation confirms that `account_expanded` was a prerequisite for `index_accounts`.

**Applicability**:  
This rule applies when the target deliverable explicitly requires `account_index` and the worksheet lacks `account_expanded` in the starting stock. The trajectory demonstrates that failing to expand the account group first would prevent indexing (as `index_accounts` would lack its prerequisite).

**Unresolved Cases**:  
- **Untested Possibility**: Could `expand_period` or `expand_store` be performed first without affecting the validity of `index_accounts`? The evidence does not rule this out, as the trajectory does not test alternative expansion orders.  
- **Evidence-Ruled-Out Case**: The trajectory confirms that `index_accounts` cannot be applied without `account_expanded` (as seen in Step 3, where `account_expanded` was already available).  

**Alternative Explanations**:  
While the trajectory supports the necessity of `expand_account` for `index_accounts`, other workflows might exist if the supplier’s batch already includes `account_expanded` (not tested here). This skill is provisional and context-dependent on the starting stock configuration.
