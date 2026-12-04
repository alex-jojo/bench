---
name: dependency-r10-r15
description: |
  Provisional Skill: Account Expansion Precedence for Mapping
---

### Provisional Skill: Account Expansion Precedence for Mapping

**Supported Rule:**  
Before applying `map_lines`, ensure `account_expanded` is available. The trajectory shows that attempting `map_lines` without `account_expanded` (which was in `initially_missing_outputs`) caused irreversible failure. The presence of `account_index` (from `index_accounts`) did not suffice, indicating that `expand_account` must precede `map_lines`.

**Applicability:**  
This rule applies when `map_lines` is required and `account_expanded` is not in `available_outputs`. The failure in trajectory **R15** confirms that `map_lines` depends on `account_expanded`, which was never generated due to the missing expansion step.

**Unresolved Cases:**  
- Whether `account_index` could ever substitute for `account_expanded` in other contexts (not tested here).  
- If `map_lines` could succeed with partial expansions or alternative prerequisites (not ruled out by this case).  

**Observations Cited:**  
- In **R15**, `map_lines` failed with `irreversible_failure: true` after `index_accounts` (which produced `account_index`) but without `account_expanded`.  
- `account_expanded` was in `initially_missing_outputs` and never generated, confirming it was a prerequisite not met.  

**Alternative Explanations Preserved:**  
The failure might also stem from missing `source_rows` (in `initially_missing_outputs`), but the trajectory does not confirm this. Further testing would be needed to isolate whether `account_expanded` or `source_rows` was the critical missing prerequisite.

## Workflow
1. [reuse skill: index-accounts-for-account-index | when: generate account index | provides: account_index]
2. Ensure `account_expanded` is available via `expand_account` before applying `map_lines`.  

## Constraints / Guardrails
- Requires `source_rows` and `dictionary_attached` to be available in the worksheet before applying the reused `index-accounts-for-account-index` skill.
- Fails if prerequisites are missing (e.g., `dictionary_attached` not attached or `source_rows` not expanded).

## Output
`account_index` (mapping of source account codes to supplier record keys)
