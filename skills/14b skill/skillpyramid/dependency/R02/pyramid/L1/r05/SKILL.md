---
name: dependency-r02-r05
description: |
  Provisional Skill: Delegates to shared index-accounts-map-lines workflow after expanding account group to generate mapped_rows
---

### Provisional Skill:  
**When the deliverable requires `mapped_rows` and the worksheet lacks `account_index` and `source_rows`, prioritize `expand_account` → [reuse index-accounts-map-lines] → `publish`.**  

#### Observations:  
- Trajectory **R05** successfully achieved the target by first expanding the account group (via `expand_account`) to expose `source_rows`, then reusing the shared `index-accounts-map-lines` workflow (which handles `index_accounts` → `map_lines`) to produce `mapped_rows`.  
- This sequence reused existing outputs (`dictionary_attached`, `period_expanded`, `store_expanded`) and avoided redundant operations, meeting the deliverable with **4 optimal calls**.  

#### Applicability:  
- This rule applies when:  
  - The required output is `mapped_rows`.  
  - The worksheet lacks `account_index` and `source_rows` (common in "Reporting-line detail" tasks).  
  - No prior expansions or indexes are present.  

#### Unresolved Cases:  
- **Untested possibility**: Could `expand_account` precede `index_accounts` if `source_rows` are already exposed? (Not ruled out here; this trajectory’s success does not confirm or deny this alternative.)  
- **Ruled out**: Directly calling `map_lines` without `account_index` or `source_rows` (as seen in failed episodes where prerequisites were missing).  

#### Notes:  
- A single trajectory cannot confirm this is the *only* valid sequence, but it is a **supported rule** for this instance.  
- Always verify `available_outputs` after expansions to confirm prerequisites for subsequent steps.

## Workflow
1. Apply `expand_account` to expose `source_rows`  
2. [reuse skill: index-accounts-map-lines | when: deliverable requires mapped_rows | provides: mapped_rows]  
3. Apply `publish` to submit the worksheet  

## Verification
Confirm `mapped_rows` appears in `available_outputs` after the reuse step completes.  

## Constraints / Guardrails
- Requires `dictionary_attached` and `source_rows` to be present (via `expand_account`)  
- Cannot be applied if `mapped_rows` already exists  
- Avoids redundant operations by assuming no prior indexing/mapping  

## Output
`mapped_rows` with reporting lines assigned to source postings
