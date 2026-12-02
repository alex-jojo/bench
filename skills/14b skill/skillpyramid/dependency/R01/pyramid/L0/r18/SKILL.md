---
name: dependency-r01-r18
description: |
  Provisional Skill: Account Expansion Dependency
---

### Provisional Skill: Account Expansion Dependency

**Observations:**
- The required deliverable `account_expanded` was never produced in trajectory **R18**.
- Expanding period (`expand_period`) and store (`expand_store`) groups did not fulfill the target of materializing source account codes.
- Publication failed despite completing 2 of 3 required outputs (`period_expanded`, `store_expanded`), confirming that **only `account_expanded` satisfies the handoff target**.

**Applicable Rules:**
- **Expand_account is required** to meet the deliverable. Expanding other groups (period/store) does not substitute for this.
- **Publication depends on required_output** being fully satisfied. Partial completion (2/3 outputs) is insufficient.

**Unresolved Cases:**
- Whether `expand_account` would succeed if called (not tested in R18).
- Whether alternative sequences (e.g., `expand_account` first) could reduce calls while meeting requirements.

**Evidence-Ruled-Out Possibilities:**
- Expanding period/store groups alone can fulfill the account handoff target (disproven by R18's failed publication).
- Publication can proceed without `account_expanded` (disproven by R18's terminal outcome).

**Alternative Explanations:**
- The supplier's batch might already contain `account_expanded` (but this was not in starting_stock).
- The `account_index` and `dictionary_attached` might indirectly enable account expansion (but this was not validated in R18).
