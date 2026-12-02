---
name: dependency-r01-r13
description: |
  Provisional Skill: Account Expansion Prerequisites
---

### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
Expanding an account group (`expand_account`) requires prior completion of the account index (`account_index`) and attachment of the account dictionary (`dictionary_attached`). These prerequisites ensure the account codes are materialized correctly before expansion.

**Applicability:**  
- Observed in trajectory **R13**: The attempt to call `expand_account` failed (voided the candidate) after only `expand_period` was completed. The `account_index` (a starting stock item) was present, but the `dictionary_attached` output was missing. This suggests the dictionary was not loaded, violating the implicit dependency for `expand_account`.  
- The required output `account_expanded` could not be achieved because the prerequisite steps (e.g., `load_dictionary`) were not executed before `expand_account`.

**Unresolved Cases:**  
- It is unclear whether `account_index` alone suffices for `expand_account` or if `dictionary_attached` is strictly required. The evidence rules out skipping these steps but does not confirm their exact order.  
- Alternative explanations (e.g., `expand_account` might work without `dictionary_attached` if `account_index` is sufficient) remain possible but untested in this trajectory.

**Actionable Insight:**  
To achieve `account_expanded`, prioritize loading the dictionary (`load_dictionary`) and verifying the account index (`account_index`) before invoking `expand_account`. This aligns with the observed failure in R13 and avoids voiding the candidate.
