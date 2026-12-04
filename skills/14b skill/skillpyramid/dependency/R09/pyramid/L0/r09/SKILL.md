---
name: dependency-r09-r09
description: |
  Provisional Skill: Account Expansion Precedes Indexing
---

### Provisional Skill: Account Expansion Precedes Indexing

**Supported Rule**:  
To generate the `account_index` output, the `expand_account` operation must be completed first. This is required because `index_accounts` depends on the `account_expanded` output (as seen in trajectory **R09**, steps 2 → 3). The evidence confirms that `expand_account` unlocks the necessary data structure for `index_accounts` to produce the `account_index`.

**Applicability**:  
This rule applies when the deliverable explicitly requires `account_index` and the starting stock lacks `account_expanded`. In **R09**, the initial missing outputs included `account_expanded`, and the successful workflow prioritized expanding the account group before indexing.

**Unresolved Cases**:  
- **Untested Possibility**: Could `load_dictionary` or other tools (e.g., `map_lines`) be interleaved with `expand_account` without conflict? The trajectory does not test this.  
- **Evidence-Ruled-Out Case**: Attempting `index_accounts` without first expanding the account group would void the candidate (per public instructions), as confirmed by the failure consequences described in the task context.

**Alternative Explanations**:  
While the trajectory shows `expand_account` → `index_accounts`, the task context allows reordering of "independent legal operations." However, the dependency between `account_expanded` and `index_accounts` is implicit in the tool's prerequisites and was validated here.
