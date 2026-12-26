---
name: dependency-r06-r01
description: |
  Provisional Skill: Account Expansion for Handoff
---

### Provisional Skill: Account Expansion for Handoff

**Supported Rule**:  
When the required deliverable is `account_expanded` (as in work order *ledger-r06-training-01*), **expanding the account group** (`expand_account`) is necessary if the output is missing. Once `account_expanded` is available, **publication** (`publish`) completes the order.  

**Applicability**:  
- The trajectory confirms that `expand_account` produces the required output (`account_expanded`), enabling publication.  
- Inspection (`inspect`) is unnecessary if the required output is known to be missing (as in the initial state of *R01*), though the example included it.  

**Unresolved Cases**:  
- The trajectory used 4 calls (inspect → expand → inspect → publish) but the minimum was 2. This suggests **inspections can be skipped** if the required output is explicitly known to be missing, but this remains untested.  
- The evidence does **not rule out** scenarios where intermediate inspections are required to confirm prerequisites (e.g., if `account_expanded` depended on other outputs).  

**Observations from R01**:  
- `expand_account` successfully produced `account_expanded` (step 2).  
- Publication was accepted after `account_expanded` was available (step 4).  
- Extra inspections did not prevent success but increased call count.  

**Untested Possibility**:  
- Directly applying `expand_account` without prior inspection (if the required output is known to be missing) may reduce calls.  

**Evidence-Ruled-Out Possibility**:  
- The trajectory does not support the claim that `inspect` is required to identify missing outputs (since the initial state already listed `account_expanded` as missing).
