---
name: dependency-r02-r13
description: |
  Provisional Skill: Account Expansion Dependency and Void Risk with Reuse
---

### Provisional Skill: Account Expansion Dependency and Void Risk with Reuse

**Supported Rule**:  
Expanding the `account_expanded` group requires prerequisite operations like `index_accounts` or `map_lines` to avoid voiding the candidate, even when reusing the `expand-group-to-expanded-output` skill.  

**Applicability**:  
This rule applies when the worksheet contains `base_worksheet` and `dictionary_attached` but lacks `account_index` or `mapped_rows` before attempting `expand_account`. The evidence from trajectory R13 shows that `expand_account` triggered a void when executed after `expand_period` but before these prerequisites.  

**Unresolved Cases**:  
- The trajectory does not confirm whether `index_accounts` or `map_lines` would resolve the void if applied before `expand_account`.  
- The failure could also stem from conflicting group expansions (e.g., period and account groups being mutually exclusive in this context).  

**Caveat**:  
A single trajectory cannot establish an "always" or "never" rule. Other workflows might succeed with `expand_account` if prerequisites are met.  

**Cited Evidence**:  
- Trajectory R13: `expand_account` caused a void (step 4) despite prior `expand_period` success (step 2).  
- Observations indicate missing `account_index` and `mapped_rows` in the worksheet at the time of failure.

## Workflow
1. **Check Prerequisites**: Ensure `account_index` or `mapped_rows` are present in the worksheet before attempting expansion.  
2. **Reuse Expansion Skill**: [reuse skill: expand-group-to-expanded-output | when: account expansion required | provides: period_expanded/store_expanded/account_expanded]  
3. **Verify Output**: Confirm the expanded output (`account_expanded`) is generated and the candidate is not voided.
